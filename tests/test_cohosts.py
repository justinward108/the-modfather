import pytest

from modfather.engine import Game, GameError
from test_engine import started
from test_cog_flow import world, I, run
from test_secret_setups_and_assistants import start_game
from test_signup_recovery import new_game


def test_cohost_persists_and_cannot_play_or_assist():
    g=started()
    g.set_cohost(900)
    restored=Game.from_dict(g.to_dict())
    assert restored.is_host(900) and restored.is_host(g.host_id)
    with pytest.raises(GameError): g.sub_join(900,"GM")
    with pytest.raises(GameError): g.replace(3,900,"GM")
    with pytest.raises(GameError): g.assign_assistant(900,"gm")
    with pytest.raises(GameError): g.set_cohost(3)
    g.kill(3,"Death")
    with pytest.raises(GameError): g.set_cohost(3)
    g.set_cohost(900,remove=True)
    assert not g.is_host(900) and 900 in g.former_host_ids
    with pytest.raises(GameError): g.replace(4,900,"Former GM")


async def test_cohost_has_controls_private_rooms_lock_access_and_can_remove(world):
    w=world;g=await start_game(w)
    other=w.guild.add(901,"CoGM")
    result=await run(w.cog.host_cohost,w.cog,I(w,w.host),member=other)
    assert "added" in result.said().lower(),result.said()
    assert g.is_host(other.id)
    for key,cid in g.channels.items():
        if key in ("host","dead") or key.startswith(("player:","faction:")):
            assert w.cog.channel(g,key).perms[other.id]["view_channel"] is True
    await w.cog.set_speaking(g,False)
    assert w.ch.perms[other.id]["send_messages"] is True
    edited=await run(w.cog.host_edit,w.cog,I(w,other),player=str(w.players[2].id),role="jailkeeper")
    assert "updated" in edited.said().lower(),edited.said()
    helper=w.guild.add(902,"Helper")
    assigned=await run(w.cog.host_assistant,w.cog,I(w,other),member=helper,scope="player",player=str(w.players[2].id))
    assert "assigned" in assigned.said().lower(),assigned.said()
    removed=await run(w.cog.host_cohost,w.cog,I(w,w.host),member=other,remove=True)
    assert "removed" in removed.said().lower()
    assert w.cog.channel(g,"host").perms[other.id]["view_channel"] is False
    assert w.cog.channel(g,"category").perms[other.id]["view_channel"] is False
    denied=await run(w.cog.host_actions,w.cog,I(w,other))
    assert "Only" in denied.said()


async def test_cohost_added_before_start_can_start_and_end_private_game(world):
    w=world
    g,_=await new_game(w)
    g.theme["visibility"]="private";g.theme["owner_id"]=str(w.host.id)
    other=w.guild.add(903,"CoGM")
    await run(w.cog.host_cohost,w.cog,I(w,w.host),member=other)
    assert not g.locked
    for member in w.players[:7]: g.join(member.id,member.display_name)
    result=await run(w.cog.game_start,w.cog,I(w,other))
    assert "started" in result.said().lower(),result.said()
    await w.cog.ensure_community_rooms(g)
    assert w.cog.channel(g,"host").perms[other.id]["view_channel"] is True
    result=await run(w.cog.host_end,w.cog,I(w,other),winners="Town")
    assert "Ending" in result.said(),result.said()


async def test_assistant_cannot_promote_self_or_other_hosts(world):
    w=world;g=await start_game(w)
    helper=w.guild.add(904,"Helper")
    g.assign_assistant(helper.id,"gm")
    result=await run(w.cog.host_cohost,w.cog,I(w,helper),member=helper)
    assert "Only" in result.said() and not g.is_host(helper.id)


async def test_transfer_preserves_other_cohosts_and_reconnect_access(world):
    w=world;g=await start_game(w)
    a=w.guild.add(905,"A");b=w.guild.add(906,"B")
    await run(w.cog.host_cohost,w.cog,I(w,w.host),member=a)
    await run(w.cog.host_cohost,w.cog,I(w,w.host),member=b)
    result=await run(w.cog.host_transfer,w.cog,I(w,a),new_host=a)
    assert "transfer" in result.said().lower(),result.said()
    assert g.host_id==a.id and g.is_host(b.id) and not g.is_host(w.host.id)
    assert w.cog.channel(g,"host").perms[w.host.id]["view_channel"] is False
    restored=Game.from_dict((await w.store.get_game(g.guild_id,g.id)))
    w.cog.games[g.id]=restored
    await w.cog.on_ready()
    assert w.cog.channel(restored,"host").perms[b.id]["view_channel"] is True
    assert w.cog.channel(restored,"host").perms[w.host.id]["view_channel"] is False
