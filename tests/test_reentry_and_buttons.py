import pytest

from modfather.engine import Game, GameError
from test_cog_flow import I, run, world, by_char
from test_engine import started
from test_secret_setups_and_assistants import start_game
from test_signup_recovery import new_game


async def click(w, g, member, action):
    interaction = I(w, member, data={'custom_id':f'mafia:{action}:{g.id}'})
    await w.cog.on_interaction(interaction)
    return interaction


async def test_full_join_goes_to_subs_and_leave_handles_subs_or_signups(world):
    w = world
    g, _ = await new_game(w)
    for member in w.players[:7]:
        await click(w, g, member, 'join')
    extra = w.players[7]
    result = await click(w, g, extra, 'join')
    assert extra.id in g.subs and extra.id not in g.signups
    assert 'sub list' in result.said()
    await click(w, g, extra, 'leave')
    assert extra.id not in g.subs
    await click(w, g, w.players[0], 'leave')
    assert w.players[0].id not in g.signups
    await click(w, g, extra, 'join')
    assert extra.id in g.signups and extra.id not in g.subs
    assert len(g.signups) == 7


async def test_late_join_goes_to_subs_and_active_leave_requests_a_replacement(world):
    w = world
    g = await start_game(w)
    outsider = w.guild.add(909, 'Late arrival')
    await click(w, g, outsider, 'join')
    assert outsider.id in g.subs and not g.player(outsider.id)
    active = w.guild.get_member(g.living()[0].user_id)
    await click(w, g, active, 'leave')
    assert g.player(active.id).alive and g.player(active.id).needs_replacement
    assert 'replacement is needed' in w.ch.text()
    notices = w.ch.text().count('replacement is needed')
    await click(w, g, active, 'leave')
    assert w.ch.text().count('replacement is needed') == notices
    await click(w, g, outsider, 'leave')
    assert outsider.id not in g.subs


@pytest.mark.parametrize('target', [2, 6])
def test_former_town_can_replace_town_or_mafia_with_old_life_archived(target):
    g = started()
    old_slot = g.player(3).slot
    target_slot = g.player(target).slot
    g.kill(3, 'Dead Town')
    p = g.replace(target, 3, 'Returning player')
    assert p.alive and p.slot == target_slot
    assert g.slot_holder(old_slot).user_id == 3 and not g.slot_holder(old_slot).alive
    assert len(g.players) == 7 and len(g.living()) == 6
    restored = Game.from_dict(g.to_dict())
    assert restored.player(3).slot == target_slot
    assert not restored.slot_holder(old_slot).alive
    assert len(restored.players) == 7


def test_former_mafia_cannot_return_as_town_even_after_leaving_or_a_later_life():
    g = started()
    g.kill(1, 'Dead Mafia')
    original = g.to_dict()
    with pytest.raises(GameError, match='cannot return as Town'):
        g.replace(6, 1, 'Returning Mafia')
    assert g.to_dict() == original
    g.replace(2, 1, 'Returning Mafia')
    assert g.faction_of(g.player(1))['kind'] == 'mafia'
    g.kill(1, 'Second death')
    with pytest.raises(GameError, match='cannot return as Town'):
        g.replace(6, 1, 'Returning again')
    other = started()
    other.replace(1, 55, 'New Mafia')
    with pytest.raises(GameError, match='cannot return as Town'):
        other.replace(6, 1, 'Previous Mafia occupant')


def test_historical_votes_stay_linked_to_old_town_slot_after_mafia_reentry():
    g = started()
    g.vote(4, 3)
    g.lynch(3, 'host')
    old_slot = g.player(3).slot
    g.start_night()
    g.start_day()
    g.replace(2, 3, 'Returning as Mafia')
    g.vote(4, 3)
    stats = next(row for row in g.vote_stats('all') if row['slot'] == g.player(4).slot)
    assert stats['not_mafia'] == 1 and stats['unknown'] == 1
    assert g.day_record(1)['rows'][0]['target_slot'] == old_slot
    g.kill(3, 'New role dies')
    stats = next(row for row in g.vote_stats('all') if row['slot'] == g.player(4).slot)
    assert stats['not_mafia'] == 1 and stats['mafia'] == 1


async def test_gm_reentry_updates_alive_dead_faction_and_private_room_permissions(world):
    w = world
    g = await start_game(w)
    returning = by_char(g, 'Melfi')
    member = w.guild.get_member(returning.user_id)
    original_slot = returning.slot
    old_room = w.cog.channel(g, f'player:{member.id}')
    helper = w.guild.add(707, 'Old Town helper')
    await run(w.cog.host_assistant, w.cog, I(w, w.host), member=helper, scope='player', player=str(member.id))
    g.kill(member.id, 'Dead Town')
    await w.cog.mark_dead(g, returning)
    target = by_char(g, 'Silvio')
    await click(w, g, member, 'join')
    assert member.id in g.subs and not g.player(member.id).alive
    result = await run(w.cog.host_replace, w.cog, I(w, w.host), player=str(target.user_id), new=member)
    assert 'Done' in result.said()
    assert g.player(member.id).alive and g.slot_holder(original_slot).death == 'Dead Town'
    assert w.cog.drole(g, 'alive') in member.roles and w.cog.drole(g, 'dead') not in member.roles
    assert w.cog.channel(g, 'dead').perms[member.id]['view_channel'] is False
    assert w.cog.channel(g, 'faction:Mafia').perms[member.id]['view_channel'] is True
    assert w.ch.overwrites[member].send_messages is True
    assert w.cog.channel(g, f'player:{member.id}').id != old_room.id
    assert old_room.overwrites[helper].send_messages is False
    new_room = w.cog.channel(g, f'player:{member.id}')
    assert helper not in new_room.overwrites or new_room.overwrites[helper].view_channel is False
    assert not any(a['scope'] == 'player' and a['user_id'] == helper.id for a in g.assistant_grants)
