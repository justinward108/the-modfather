import copy
import json

import pytest

from modfather import generator
from test_generator import sample
from test_web import client, login


def source():
    return generator.build_draft(sample(), 9)["theme"]


def edits(path="/name", value="New name", op="replace"):
    return {"review_notes": "Changed the title only.", "changes": [{"op":op,"path":path,"value_json":json.dumps(value)}]}


def test_targeted_revision_preserves_identity_privacy_and_source():
    original = source()
    original.update(id="saved", owner_id="1", visibility="shared")
    before = copy.deepcopy(original)
    out = generator.apply_revision(original, edits())["theme"]
    assert original == before
    assert out["name"] == "New name"
    assert out["slots"] == original["slots"]
    assert out["id"] == "saved" and out["owner_id"] == "1" and out["visibility"] == "shared"


@pytest.mark.parametrize("path,value,op", [
    ("/visibility","shared","replace"), ("/owner_id","2","replace"), ("/id","other","replace"),
    ("/slots/-1",{},"replace"), ("/slots/50",{},"remove"),
    ("/slots/0/role_key","made_up","replace"), ("/slots",[],"replace"),
    ("/announcements/day","Invalid {roles}","replace"), ("/slots/0",None,"remove"),
])
def test_invalid_revision_is_atomic(path,value,op):
    original = source()
    before = copy.deepcopy(original)
    with pytest.raises(generator.GenerationError):
        generator.apply_revision(original,edits(path,value,op))
    assert original == before


async def test_revise_unsaved_then_save_and_delete(client,monkeypatch):
    c,store = client
    login(c,1)
    original = source()
    calls=[]
    async def fake(theme,instructions):
        calls.append((copy.deepcopy(theme),instructions))
        return generator.apply_revision(theme,edits())
    monkeypatch.setattr(generator,"revise",fake)
    response=await c.post('/api/guilds/111/revise-theme',json={"theme":original,"instructions":"Change the title"})
    assert response.status==200,await response.text()
    result=(await response.json())["theme"]
    assert result["id"] is None and result["visibility"]=="private"
    assert calls[0][1]=="Change the title"
    assert await store.list_themes(111)==[]
    saved=await c.post('/api/guilds/111/themes',json=result)
    assert saved.status==201
    t=await saved.json()
    assert t["name"]=="New name" and t["owner_id"]=="1"
    assert (await c.delete(f'/api/guilds/111/themes/{t["id"]}',json={})).status==200
    assert await store.list_themes(111)==[]


async def test_saved_revision_keeps_saved_version_until_explicit_save(client,monkeypatch):
    c,store=client
    login(c,1)
    saved=await (await c.post('/api/guilds/111/themes',json=source())).json()
    saved["description"]="Unsaved human edit"
    saved["visibility"]="shared"
    async def fake(theme,instructions): return generator.apply_revision(theme,edits())
    monkeypatch.setattr(generator,"revise",fake)
    response=await c.post('/api/guilds/111/revise-theme',json={"theme":saved,"instructions":"Change the title"})
    assert response.status==200
    result=(await response.json())["theme"]
    assert result["id"]==saved["id"] and result["visibility"]=="shared"
    assert result["description"]=="Unsaved human edit"
    persisted=await store.get_theme(111,saved["id"])
    assert persisted["name"]=="Space Mystery" and persisted["visibility"]=="private"


async def test_cannot_revise_another_users_private_theme(client,monkeypatch):
    c,store=client
    t=source();t.update(id="secret",owner_id="2")
    await store.save_theme(111,t)
    login(c,1)
    response=await c.post('/api/guilds/111/revise-theme',json={"theme":t,"instructions":"Change title"})
    assert response.status==404


async def test_revision_request_sends_only_current_design(monkeypatch):
    captured={}
    async def fake(payload):
        captured.update(payload)
        return edits()
    monkeypatch.setattr(generator,"exchange",fake)
    monkeypatch.setattr(generator.config,"OPENAI_API_KEY","fake-secret")
    result=await generator.revise(source(),"Change title")
    assert result["theme"]["name"]=="New name"
    assert captured["store"] is False
    assert set(json.loads(captured["input"]))=={"theme","request"}
    assert captured["text"]["format"]["strict"] is True
