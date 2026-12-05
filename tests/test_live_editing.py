import copy

import pytest

from modfather.engine import Game, GameError
from test_engine import started
from test_cog_flow import world, I, run
from test_secret_setups_and_assistants import start_game


def test_add_action_migrates_spent_default_and_cancels_carried_kill():
    g=started()
    p=g.player(3)
    p.shots_used=1
    g.slot(p)["modifiers"]=["one_shot"]
    g.start_night()
    g.submit_faction_kill(1,5)
    g.edit_character(3,operation="add",name="Investigate",ability="investigate",uses=1)
    options=g.action_options(p)
    assert len(options)==2 and g.uses_remaining(p,options[0])==0
    assert g.uses_remaining(p,options[1])==1
    g.edit_character(1,role_key="doctor")
    assert not g.faction_kills
    assert g.slot(g.player(1))["faction"]=="Mafia"
    g=Game.from_dict(g.to_dict())
    assert g.uses_remaining(g.player(3),g.action_options(g.player(3))[0])==0


def test_edit_limit_is_total_and_reset_is_explicit():
    g=started()
    p=g.player(3)
    p.shots_used=2
    g.edit_character(3,operation="edit",action_id="default",uses=3)
    a=g.action_options(p)[0]
    assert g.uses_remaining(p,a)==1
    g.edit_character(3,operation="edit",action_id=a["id"],ability="jail",reset_uses=True)
    assert g.uses_remaining(p,g.action_options(p)[0])==3
    assert "Jail" in g.role(p)["description"]


def test_remove_last_action_does_not_restore_default_on_reload():
    g=started()
    g.edit_character(3,operation="remove",action_id="default")
    assert g.action_options(g.player(3))==[]
    g=Game.from_dict(g.to_dict())
    assert g.action_options(g.player(3))==[]
    g.start_night()
    with pytest.raises(GameError): g.submit_action(3,[4])


def test_role_change_dead_character_and_validation_atomicity():
    g=started()
    g.kill(3,"Death")
    published_flip=g.flip_text(g.player(3))
    g.player(3).shots_used=1
    g.edit_character(3,role_key="jailkeeper",character="New identity",pm_text="Your new role.")
    assert not g.player(3).alive and g.role(g.player(3))["ability"]=="jail"
    assert g.player(3).shots_used==1
    assert g.flip_text(g.player(3))==published_flip
    before=copy.deepcopy(g.to_dict())
    with pytest.raises(GameError): g.edit_character(3,role_key="missing_role")
    assert g.to_dict()==before
    g.end(["Town"])
    with pytest.raises(GameError): g.edit_character(3,role_key="doctor")


async def test_commands_private_host_only_and_custom_actions(world):
    w=world
    g=await start_game(w)
    member=w.players[2]
    uid=member.id
    public_before=list(w.ch.sent)
    denied=await run(w.cog.host_edit,w.cog,I(w,member),player=str(uid),role="jailkeeper")
    assert "host" in denied.said().lower() or "gm" in denied.said().lower()
    result=await run(w.cog.host_edit,w.cog,I(w,w.host),player=str(uid),role="jailkeeper")
    assert "updated" in result.said().lower(),result.said()
    assert g.role(g.player(uid))["ability"]=="jail"
    result=await run(w.cog.host_addaction,w.cog,I(w,w.host),player=str(uid),name="One-off check",ability="investigate",uses=1)
    assert "added" in result.said().lower(),result.said()
    action=g.action_options(g.player(uid))[-1]
    await run(w.cog.host_editaction,w.cog,I(w,w.host),player=str(uid),action=action["id"],uses=2)
    assert g.action_options(g.player(uid))[-1]["uses"]==2
    await run(w.cog.host_removeaction,w.cog,I(w,w.host),player=str(uid),action=action["id"])
    assert len(g.action_options(g.player(uid)))==1
    assert w.ch.sent==public_before
    persisted=await w.store.get_game(g.guild_id,g.id)
    assert Game.from_dict(persisted).role(Game.from_dict(persisted).player(uid))["ability"]=="jail"
