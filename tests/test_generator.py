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
    async def fake(count, description, factions, required_roles):
        calls.append((count, description, factions, required_roles))
        return generator.build_draft(sample(), count, factions, required_roles)
    monkeypatch.setattr(generator, "generate", fake)
    response = await c.post(path, json=body)
    assert response.status == 200
    result = await response.json()
    assert calls == [(9, "Space mystery", [], [])]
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
    await generator.request_ai(9, "Mystery", ["Town", "Mafia"], [{"role_key": "jailkeeper", "faction": "Town"}])
    selected = captured["json"]
    preferences = json.loads(selected["input"])
    assert preferences["factions"] == ["Town", "Mafia"]
    assert preferences["required_roles"][0]["role"]["ability"] == "jail"
    assert selected["text"]["format"]["schema"]["properties"]["slots"]["items"]["properties"]["faction"]["enum"] == ["Town", "Mafia"]
    assert generator.SCHEMA["properties"]["slots"]["items"]["properties"]["faction"]["enum"] == ["Town", "Mafia", "Third Party"]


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


def test_optional_inputs_and_repeated_roles():
    body = {"players": 9, "description": "Mystery", "factions": ["Town", "Mafia", "Town"],
            "required_roles": [{"role_key": "jailkeeper", "faction": "Town"},
                               {"role_key": "jailkeeper", "faction": None}]}
    count, description, factions, required = generator.inputs(body)
    assert factions == ["Town", "Mafia"] and len(required) == 2
    raw = sample()
    raw["slots"][2]["required_role_index"] = 0
    raw["slots"][3]["required_role_index"] = 1
    out = generator.build_draft(raw, count, factions, required)["theme"]
    assert [f["name"] for f in out["factions"]] == factions
    assert out["slots"][2]["role_key"] == out["slots"][3]["role_key"] == "jailkeeper"
    # The requested catalog role's mechanics override the AI's suggested protect action.
    assert themes.slot_role(out, out["slots"][2])["ability"] == "jail"
    assert not out["settings"]["public_roster"]


@pytest.mark.parametrize("preferences", [
    {"factions": ["Mafia"]}, {"factions": ["Town"]}, {"factions": ["Cult"]},
    {"factions": "Town"}, {"required_roles": [{"role_key": "missing"}]},
    {"factions": ["Town", "Mafia"], "required_roles": [{"role_key": "cop", "faction": "Third Party"}]},
    {"required_roles": [{"role_key": "cop"}]*10},
])
def test_invalid_preferences(preferences):
    with pytest.raises(themes.ThemeError):
        generator.inputs({"players": 9, "description": "Mystery", **preferences})


@pytest.mark.parametrize("change", ["missing", "duplicate", "wrong_faction", "extra_faction"])
def test_draft_must_respect_preferences(change):
    raw = sample()
    required = [{"role_key": "cop", "faction": "Town"}]
    raw["slots"][2]["required_role_index"] = 0
    if change == "missing": raw["slots"][2]["required_role_index"] = None
    if change == "duplicate": raw["slots"][3]["required_role_index"] = 0
    if change == "wrong_faction": raw["slots"][0]["required_role_index"] = 0; raw["slots"][2]["required_role_index"] = None
    if change == "extra_faction":
        raw["slots"][3].update(faction="Third Party", actions=[{"name":"Kill","ability":"kill","uses":None}], killer_win="sole_survivor")
    with pytest.raises(generator.GenerationError):
        generator.build_draft(raw, 9, ["Town", "Mafia"], required)


def test_town_and_independent_killer_without_mafia():
    raw = sample()
    raw["slots"][0].update(faction="Third Party", actions=[{"name":"Kill","ability":"kill","uses":None}], killer_win="sole_survivor")
    raw["slots"][1]["faction"] = "Town"
    out = generator.build_draft(raw, 9, ["Town", "Third Party"])["theme"]
    assert {f["name"] for f in out["factions"]} == {"Town", "Third Party"}
    with pytest.raises(generator.GenerationError):
        generator.build_draft(raw, 9, ["Town", "Mafia", "Third Party"])
