from types import SimpleNamespace as NS

import discord
import pytest

from modfather.engine import Game
from test_cog_flow import I, run, world
from test_secret_setups_and_assistants import start_game


async def test_majority_lock_precedes_every_announcement_and_pin_and_overrides_member_allows(world):
    w = world
    g = await start_game(w)
    for p in g.players.values():
        await w.ch.set_permissions(w.guild.get_member(p.user_id), send_messages=True, send_messages_in_threads=True)
    original_send = w.ch.send
    original_edit = w.ch.edit
    order = []
    async def edit(**kw):
        order.append('lock')
        await original_edit(**kw)
    async def send(content=None, **kw):
        order.append('announcement')
        for p in g.players.values():
            overwrite = w.ch.overwrites[w.guild.get_member(p.user_id)]
            assert overwrite.send_messages is False
            assert overwrite.send_messages_in_threads is False
        return await original_send(content, **kw)
    w.ch.edit = edit
    w.ch.send = send
    target = list(g.players.values())[0]
    voters = [p for p in g.living() if p.user_id != target.user_id]
    for p in voters[:4]:
        await w.cog.handle_vote(g, p.user_id, target.user_id)
    assert order[0] == 'lock'
    assert 'announcement' in order[1:]
    assert g.locked and w.ch.overwrites[w.host].send_messages is True
    assert w.ch.overwrites[w.guild.me].send_messages is True


async def test_unlock_keeps_dead_players_silent_and_restores_original_overwrites(world):
    w = world
    # Establish original channel settings before the first lock/open operation.
    watcher = w.guild.add(444, 'Watcher')
    await w.ch.set_permissions(watcher, view_channel=True, send_messages=False)
    original_allow, original_deny = w.ch.overwrites[watcher].pair()
    g = await start_game(w)
    victim = list(g.players.values())[0]
    g.kill(victim.user_id, 'Test death')
    await w.cog.set_speaking(g, False)
    await w.cog.set_speaking(g, True)
    assert w.ch.overwrites[w.guild.get_member(victim.user_id)].send_messages is False
    alive = g.living()[0]
    assert w.ch.overwrites[w.guild.get_member(alive.user_id)].send_messages is True
    restored = Game.from_dict(g.to_dict())
    await w.cog.release_channel(restored)
    assert w.ch.overwrites[watcher].pair() == (original_allow, original_deny)
    assert set(w.ch.overwrites) == {watcher}


async def test_bulk_lock_failure_tries_member_denies_and_reports_actual_failure(world):
    w = world
    g = await start_game(w)
    async def failed_edit(**kw):
        raise discord.Forbidden(NS(status=403, reason='Forbidden'), 'No permission')
    w.ch.edit = failed_edit
    # Bulk failure still attempts all individual members.
    assert await w.cog.set_speaking(g, False)
    assert all(w.ch.overwrites[w.guild.get_member(p.user_id)].send_messages is False for p in g.players.values())
    async def failed_set_permissions(*args, **kw):
        raise discord.Forbidden(NS(status=403, reason='Forbidden'), 'No permission')
    w.ch.set_permissions = failed_set_permissions
    assert not await w.cog.set_speaking(g, False)
    assert 'could not be fully locked' in w.cog.channel(g, 'host').text()


async def test_gm_is_warned_that_administrator_players_can_bypass_discord_locks(world):
    w = world
    g = await start_game(w)
    member = w.guild.get_member(g.living()[0].user_id)
    member.guild_permissions.administrator = True
    await w.cog.set_speaking(g, False)
    assert 'bypass channel locks' in w.cog.channel(g, 'host').text()
    assert 'Administrator permission' not in w.ch.text()
