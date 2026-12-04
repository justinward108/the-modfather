import pytest

from modfather import render, themes
from modfather.cog import GameCog
from modfather.engine import Game, GameError
from test_cog_flow import I, run, world, by_char
from test_engine import started


async def start_game(w):
    await run(w.cog.game_new, w.cog, I(w, w.host), theme='sop', players=7)
    g = w.cog.game_in_channel(w.ch.id)
    for member in w.players[:7]:
        g.join(member.id, member.display_name)
    await run(w.cog.game_start, w.cog, I(w, w.host))
    return g


async def test_signup_and_start_never_publish_a_role_roster_even_for_legacy_themes(world):
    w = world
    t = await w.store.get_theme(w.guild.id, 'sop')
    t['settings']['public_roster'] = True
    await w.store.save_theme(w.guild.id, t)
    g = await start_game(w)
    fields = w.cog.signup_embed(g).fields
    assert not any('roster' in field.name.lower() for field in fields)
    assert 'Godfather' not in w.ch.text() and 'Doctor' not in w.ch.text()
    assert 'Godfather' in w.cog.channel(g, 'host').text()
    assert w.cog.game.get_command('roster') is None
    assert not hasattr(w.cog, 'game_roster')
    choices = await w.cog.ac_claim_role(I(w, w.players[0]), '')
    assert not choices
    choices = await w.cog.ac_claim_char(I(w, w.players[0]), '')
    assert not choices
    targets = await w.cog.ac_alive(I(w, w.players[0]), '')
    assert all('Tony' not in c.name and 'Melfi' not in c.name for c in targets)


async def test_dead_channel_and_all_non_town_channels_exist_with_private_player_rooms(world):
    w = world
    g = await start_game(w)
    assert w.cog.channel(g, 'dead')
    assert w.cog.channel(g, 'faction:Mafia')
    assert w.cog.channel(g, 'faction:Third Party')  # exists even without living members
    assert not w.cog.channel(g, 'faction:Town')
    for p in g.players.values():
        room = w.cog.channel(g, f'player:{p.user_id}')
        assert room and room.overwrites[w.guild.default_role].view_channel is False
        assert room.overwrites[w.guild.get_member(p.user_id)].view_channel is True
        assert room.overwrites[w.host].view_channel is True
        assert any('You are' in message for message in room.sent)


async def test_dead_mafia_can_assist_only_their_faction_without_gm_or_enemy_access(world):
    w = world
    g = await start_game(w)
    mafia = by_char(g, 'Tony')
    member = w.guild.get_member(mafia.user_id)
    g.kill(mafia.user_id, 'Lynched')
    await w.cog.mark_dead(g, mafia)
    await run(w.cog.host_assistant, w.cog, I(w, w.host), member=member, scope='faction', faction='Mafia')
    assert w.cog.channel(g, 'faction:Mafia').perms[member.id] == {'view_channel':True, 'send_messages':True}
    assert w.cog.channel(g, 'faction:Third Party').perms[member.id]['view_channel'] is False
    assert w.cog.channel(g, 'host').perms[member.id]['view_channel'] is False
    town = by_char(g, 'Melfi')
    assert w.cog.channel(g, f'player:{town.user_id}').perms[member.id]['view_channel'] is False
    assert w.cog.channel(g, 'dead').perms[member.id]['view_channel'] is True
    with pytest.raises(GameError):
        g.assign_assistant(member.id, 'gm')
    with pytest.raises(GameError):
        g.submit_action(member.id, [town.user_id])
    with pytest.raises(GameError):
        g.revive(member.id)
    restored = Game.from_dict(g.to_dict())
    assert restored.assistant_grants == g.assistant_grants
    await run(w.cog.host_assistant, w.cog, I(w, w.host), member=member, remove=True)
    assert w.cog.channel(g, 'faction:Mafia').perms[member.id] == {'view_channel':True, 'send_messages':False}


def test_gm_can_choose_support_targets_to_match_custom_character_rules():
    g = started()
    g.kill(1, 'Dead')
    g.assign_assistant(1, 'player', 3)
    assert g.assistant_grants == [{'user_id':1, 'scope':'player', 'target':3}]


async def test_assistants_have_scoped_access_and_cannot_play_or_use_gm_controls(world):
    w = world
    g = await start_game(w)
    outsider = w.guild.add(777, 'Assistant')
    target = by_char(g, 'Melfi')
    inter = await run(w.cog.host_assistant, w.cog, I(w, w.host), member=outsider, scope='player', player=str(target.user_id))
    assert 'assigned' in inter.said()
    assert all(private for _, private in inter.out)
    assert w.cog.channel(g, f'player:{target.user_id}').perms[outsider.id]['view_channel']
    assert not w.cog.channel(g, 'host').perms[outsider.id]['view_channel']
    assert not w.cog.channel(g, 'faction:Mafia').perms[outsider.id]['view_channel']
    with pytest.raises(GameError):
        g.replace(target.user_id, outsider.id, outsider.display_name)
    denied = await run(w.cog.host_resolve, w.cog, I(w, outsider))
    assert 'GM controls' in denied.said()
    living = w.guild.get_member(target.user_id)
    with pytest.raises(GameError):
        g.assign_assistant(living.id, 'faction', 'Mafia')
    await run(w.cog.host_assistant, w.cog, I(w, w.host), member=outsider, remove=True)
    assert not w.cog.channel(g, f'player:{target.user_id}').perms[outsider.id]['view_channel']


async def test_gm_overview_is_explicit_and_does_not_grant_mutation_controls(world):
    w = world
    g = await start_game(w)
    outsider = w.guild.add(778, 'GM helper', admin=True)
    await run(w.cog.host_assistant, w.cog, I(w, w.host), member=outsider, scope='gm')
    assert w.cog.channel(g, 'host').perms[outsider.id]['view_channel']
    assert w.cog.channel(g, 'faction:Mafia').perms[outsider.id]['view_channel']
    with pytest.raises(GameError):
        await w.cog.require_host(I(w, outsider), g)


async def test_private_actions_and_results_are_visible_only_in_the_players_gm_room(world):
    w = world
    g = await start_game(w)
    doctor = by_char(g, 'Melfi')
    target = by_char(g, 'Artie')
    await w.cog.begin_night(g)
    await run(w.cog.action_cmd, w.cog, I(w, w.guild.get_member(doctor.user_id)), target=str(target.user_id))
    assert 'Queued action' in w.cog.channel(g, f'player:{doctor.user_id}').text()
    assert 'Queued action' not in w.ch.text()


def test_claims_and_old_saved_claims_do_not_confirm_secret_role_information():
    g = started()
    c = g.claim(3, character='Doc')
    c.update(implied_role='Doctor', implied_characters=['Doc'], consistent=False, character_known=True)
    board = render.claims_board(g)
    assert 'Doctor' not in board and 'not a pair' not in board
    assert 'Doc' not in render.status(g) and 'Sherlock' not in render.status(g)
    assert not themes.validate({**g.theme, 'settings':{'public_roster':True}})['settings']['public_roster']


async def test_resumed_games_repair_missing_channels_without_duplicate_creation(world):
    w = world
    g = await start_game(w)
    for key in ('dead', 'host', 'faction:Third Party'):
        w.guild.channels.pop(g.channels[key])
    await w.cog.on_ready()
    assert w.cog.channel(g, 'dead') and w.cog.channel(g, 'host')
    assert w.cog.channel(g, 'faction:Third Party')
    assert not w.cog.channel(g, 'faction:Town')
    channel_count = len(w.guild.channels)
    await w.cog.on_ready()
    assert len(w.guild.channels) == channel_count
    assert 'Godfather' not in w.ch.text()


async def test_host_delivery_failure_never_posts_private_information_publicly(world):
    w = world
    g = await start_game(w)
    w.guild.channels.pop(g.channels['host'])
    w.host.dm_open = False
    await w.cog.tell_host(g, 'CONFIDENTIAL role assignments')
    assert 'CONFIDENTIAL' not in w.ch.text()


def test_roster_is_not_registered_in_any_player_command_group():
    assert GameCog.game.get_command('roster') is None
    assert all(command.name != 'roster' for command in GameCog.game.walk_commands())
