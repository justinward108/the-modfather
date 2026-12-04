import pytest

from modfather import generator, themes
from modfather.engine import Game, GameError
from test_engine import started, make_theme
from test_generator import sample
from test_cog_flow import world
from test_secret_setups_and_assistants import start_game


def phoenix():
    t = make_theme()
    t["slots"][5]["auto_resurrect"] = True
    return started(t)


def test_day_death_returns_at_next_dawn_once_with_state_intact():
    g = phoenix()
    g.player(6).shots_used = 1
    g.kill(6, "Lynched Day 1")
    p = g.player(6)
    assert not p.alive and p.resurrection_due == 2 and p.resurrection_used
    assert g.check_win() is None
    with pytest.raises(GameError): g.assign_assistant(6, "player", 3)
    with pytest.raises(GameError): g.replace(3, 6, "Returning")
    g = Game.from_dict(g.to_dict())
    g.start_night()
    g.apply_night(g.resolve_night())
    assert [p.user_id for p in g.resurrect_at_dawn()] == [6]
    assert g.player(6).alive and g.player(6).shots_used == 1
    assert not g.resurrect_at_dawn()
    g.kill(6, "Killed again")
    assert g.player(6).resurrection_due is None and not g.player(6).alive


def test_night_death_returns_in_same_dawn_and_preview_spends_nothing():
    g = phoenix()
    g.start_night()
    g.submit_faction_kill(1, 6)
    report = g.resolve_night()
    assert not g.player(6).resurrection_used and g.player(6).alive
    assert any(uid == 6 for uid, _ in report["deaths"])
    g.apply_night(report)
    assert not g.player(6).alive
    assert g.resurrect_at_dawn()[0].user_id == 6


def test_gm_deaths_bypass_and_manual_revive_clears_pending():
    g = phoenix()
    g.kill(6, "Modkill", allow_resurrection=False)
    assert g.player(6).resurrection_due is None
    g.revive(6)
    g.kill(6, "Normal death")
    assert g.player(6).resurrection_due is not None
    g.revive(6)
    assert g.player(6).resurrection_due is None and not g.resurrect_at_dawn()
    g = phoenix()
    g.start_night()
    g.queue_host_kill(6)
    g.apply_night(g.resolve_night())
    assert not g.player(6).alive and not g.resurrect_at_dawn()


def test_pending_return_defers_win_until_return():
    g = phoenix()
    g.theme["slots"][0]["auto_resurrect"] = True
    g.kill(1,"Lynch")
    g.kill(2,"Host",allow_resurrection=False)
    assert g.check_win() is None
    g.resurrect_at_dawn()
    assert g.check_win() is None  # The returned Mafia remains a threat.
    g.kill(1,"Again")
    assert g.check_win() == ["Town"]


def test_mixed_ai_draft_has_real_vanilla_and_one_use():
    raw = sample()
    raw["slots"][2]["actions"][0]["uses"] = 1
    out = generator.build_draft(raw, 9, mix={"vanilla_townies":3,"one_use_roles":1})["theme"]
    assert sum(s["role_key"] == "vanilla_townie" for s in out["slots"]) >= 3
    assert themes.slot_role(out,out["slots"][2])["night_actions"][0]["uses"] == 1
    with pytest.raises(generator.GenerationError):
        generator.build_draft(sample(),9,mix={"one_use_roles":1})
    with pytest.raises(themes.ThemeError):
        generator.mix_inputs({"vanilla_townies":8,"one_use_roles":2},9)


async def test_pending_player_denied_dead_chat_then_returns_with_permissions(world):
    w=world
    g=await start_game(w)
    p=g.player(w.players[5].id)
    g.slot(p)["auto_resurrect"]=True
    g.kill(p.user_id,"Lynch")
    await w.cog.mark_dead(g,p)
    dead=w.cog.channel(g,"dead")
    assert dead.perms[p.user_id]["view_channel"] is False
    await w.cog.sync_assistant_access(g,p.user_id)
    assert dead.perms[p.user_id]["view_channel"] is False
    g.start_night()
    await w.cog.begin_day(g)
    assert p.alive and p.resurrection_due is None
    assert dead.perms[p.user_id]["view_channel"] is False
    assert any("returned to life" in str(s) for s in w.ch.sent)
    g.kill(p.user_id,"Second death")
    await w.cog.mark_dead(g,p)
    assert dead.perms[p.user_id]["view_channel"] is True
