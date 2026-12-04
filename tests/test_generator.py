import json

import pytest

from modfather import config, generator, themes
from test_web import client, login


def sample(count=9):
    return {"name": "Space Mystery", "description": "Trouble aboard the ship.",
            "review_notes": "Two Mafia, seven Town. Review the investigation and protection balance.",
            "day_announcement": "Dawn over {theme}. {alive} remain.", "night_announcement": "Night {day} falls.",
            "slots": [{"character": f"Crew {i+1}", "role": "Medic" if i == 2 else "Crewmate",
                       "faction": "Mafia" if i < 2 else "Town", "description": "Your ship needs you.",
                       "pm_text": "You are {character}, the {role}, aligned with {faction}.",
                       "actions": [{"name": "Protect", "ability": "protect", "uses": 2}] if i == 2 else [],
                       "killer_win": "legacy", "kill_goal": 3} for i in range(count)]}


def test_draft_exact_count_actions_and_privacy():
    out = generator.build_draft(sample(), 9)
    t = themes.validate({**out["theme"], "id": "preview"})
    assert themes.supported_counts(t) == [9]
    assert t["visibility"] == "private" and not t["settings"]["public_roster"]
    assert themes.slot_role(t, t["slots"][2])["night_actions"][0]["uses"] == 2
    assert themes.slot_role(t, t["slots"][3])["ability"] == "none"
    assert out["theme"]["id"] is None
    assert "Two Mafia" not in t["description"]


@pytest.mark.parametrize("mutate", [
    lambda r: r["slots"].pop(),
    lambda r: r["slots"][0].update(character="Crew 2"),
    lambda r: r["slots"][2]["actions"][0].update(ability="revive"),
    lambda r: r["slots"][2]["actions"][0].update(uses=0),
    lambda r: r.update(day_announcement="Secret {roles}"),
    lambda r: [s.update(faction="Mafia") for s in r["slots"]],
    lambda r: r["slots"][2].update(killer_win="kill_goal"),
])
def test_reject_unplayable_drafts(mutate):
    raw = sample()
    mutate(raw)
    with pytest.raises(generator.GenerationError):
        generator.build_draft(raw, 9)


@pytest.mark.parametrize("body", [[], {}, {"players": True, "description": "hello"},
                                 {"players": 4, "description": "hello"},
                                 {"players": 31, "description": "hello"},
                                 {"players": 9, "description": " "}])
def test_invalid_inputs(body):
    with pytest.raises(themes.ThemeError):
        generator.inputs(body)


async def test_endpoint_auth_unsaved_and_rate_limit(client, monkeypatch):
    c, store = client
    path = "/api/guilds/111/generate-theme"
    body = {"players": 9, "description": "Space mystery"}
    assert (await c.post(path, json=body)).status == 401
    login(c, 2)
    assert (await c.post(path, json=body)).status == 403
    login(c, 1)
    calls = []
    async def fake(count, description):
        calls.append((count, description))
        return generator.build_draft(sample(), count)
    monkeypatch.setattr(generator, "generate", fake)
    response = await c.post(path, json=body)
    assert response.status == 200
    result = await response.json()
    assert calls == [(9, "Space mystery")]
    assert await store.list_themes(111) == []
    saved = await c.post("/api/guilds/111/themes", json=result["theme"])
    assert saved.status == 201
    assert (await saved.json())["owner_id"] == "1"
    assert (await c.post(path, json=body)).status == 429


async def test_missing_key_is_actionable(client, monkeypatch):
    c, _ = client
    login(c, 1)
    monkeypatch.setattr(config, "OPENAI_API_KEY", "")
    response = await c.post("/api/guilds/111/generate-theme", json={"players": 9, "description": "Space"})
    assert response.status == 503
    assert "OPENAI_API_KEY" in (await response.json())["error"]


async def test_response_api_contract(monkeypatch):
    captured = {}
    class Response:
        status = 200
        async def __aenter__(self): return self
        async def __aexit__(self, *args): pass
        async def json(self):
            return {"status": "completed", "output": [{"content": [{"type": "output_text", "text": json.dumps(sample())}]}]}
    class Session:
        def __init__(self, **kwargs): pass
        async def __aenter__(self): return self
        async def __aexit__(self, *args): pass
        def post(self, url, **kwargs):
            captured.update(url=url, **kwargs)
            return Response()
    monkeypatch.setattr(generator.aiohttp, "ClientSession", Session)
    monkeypatch.setattr(config, "OPENAI_API_KEY", "test-secret")
    out = await generator.generate(9, "Space mystery")
    assert len(out["theme"]["slots"]) == 9
    payload = captured["json"]
    assert payload["store"] is False and payload["text"]["format"]["strict"]
    assert json.loads(payload["input"]) == {"players": 9, "description": "Space mystery"}
    assert "test-secret" not in json.dumps(out)


@pytest.mark.parametrize("status,data", [(401, {}), (429, {}),
    (200, {"status": "incomplete"}),
    (200, {"status": "completed", "output": [{"content": [{"type": "refusal", "refusal": "No"}]}]}),
    (200, {"status": "completed", "output": [{"content": [{"type": "output_text", "text": "broken JSON"}]}]})])
async def test_service_failures_do_not_leak_provider_details(monkeypatch, status, data):
    class Response:
        async def __aenter__(self): return self
        async def __aexit__(self, *args): pass
        async def json(self): return data
    Response.status = status
    class Session:
        def __init__(self, **kwargs): pass
        async def __aenter__(self): return self
        async def __aexit__(self, *args): pass
        def post(self, *args, **kwargs): return Response()
    monkeypatch.setattr(generator.aiohttp, "ClientSession", Session)
    with pytest.raises(generator.GenerationError):
        await generator.request_ai(9, "Space mystery")
