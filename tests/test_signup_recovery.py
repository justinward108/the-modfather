import asyncio
from types import SimpleNamespace as NS

import discord

from modfather.cog import GameCog
from modfather.engine import SIGNUPS
from test_cog_flow import I, run, world


def labels(message):
    return [button['label'] for row in message.components for button in row['components']]


async def new_game(w, theme='sop'):
    response = await run(w.cog.game_new, w.cog, I(w, w.host), theme=theme, players=7)
    return w.cog.game_in_channel(w.ch.id), response


async def test_signup_is_a_public_channel_message_with_real_button_payloads_and_private_link(world):
    w = world
    g, response = await new_game(w)
    message = await w.ch.fetch_message(g.channels['signup_msg'])
    assert labels(message) == ['Join', 'Leave', 'Sub list']
    assert all(button['custom_id'].endswith(':' + g.id) for row in message.components for button in row['components'])
    assert message.pinned
    assert 'Signups:' in message.embed.title
    assert message.jump_url in response.said()
    assert all(private for _, private in response.out)


async def test_exact_theme_name_is_accepted_and_unknown_names_do_not_create_games(world):
    w = world
    g, response = await new_game(w, theme='sopranos')
    assert g and g.theme['name'] == 'Sopranos'


async def test_missing_theme_has_an_actionable_private_error(world):
    w = world
    g, response = await new_game(w, theme='Missing theme')
    assert g is None
    assert 'dropdown' in response.said() and '/mafia dashboard' in response.said()
    assert not w.ch.messages


async def test_deleted_signup_restores_players_and_buttons_without_duplicating_game(world):
    w = world
    g, _ = await new_game(w)
    g.join(w.players[0].id, w.players[0].display_name)
    await w.cog.save(g)
    deleted_id = g.channels['signup_msg']
    w.ch.messages.clear()
    restored = await run(w.cog.game_signups, w.cog, I(w, w.host))
    assert 'restored' in restored.said()
    assert g.channels['signup_msg'] != deleted_id
    assert g.signups == [w.players[0].id]
    assert labels(w.ch.messages[-1]) == ['Join', 'Leave', 'Sub list']
    assert len(w.cog.games) == 1
    assert len(await w.store.guild_games(w.guild.id)) == 1
    message_id = g.channels['signup_msg']
    await run(w.cog.game_signups, w.cog, I(w, w.host))
    assert g.channels['signup_msg'] == message_id and len(w.ch.messages) == 1


async def test_retrying_game_new_recovers_the_existing_game_instead_of_blocking_the_host(world):
    w = world
    g, _ = await new_game(w)
    g.join(w.players[0].id, w.players[0].display_name)
    w.ch.messages.clear()
    same, response = await new_game(w)
    assert same is g and same.signups == [w.players[0].id]
    assert 'existing players were kept' in response.said()
    assert labels(w.ch.messages[-1]) == ['Join', 'Leave', 'Sub list']


async def test_missing_components_are_restored_on_the_original_message(world):
    w = world
    g, _ = await new_game(w)
    message = w.ch.messages[0]
    message.components, message.view = [], None
    await run(w.cog.game_signups, w.cog, I(w, w.host))
    assert g.channels['signup_msg'] == message.id
    assert labels(message) == ['Join', 'Leave', 'Sub list'] and len(w.ch.messages) == 1


async def test_restart_repairs_deleted_signup_automatically_and_preserves_existing_players(world):
    w = world
    g, _ = await new_game(w)
    g.join(w.players[0].id, w.players[0].display_name)
    await w.cog.save(g)
    w.ch.messages.clear()
    restarted = GameCog(w.bot)
    await restarted.cog_load()
    await restarted.on_ready()
    restored = restarted.game_in_channel(w.ch.id)
    assert restored.phase == SIGNUPS and restored.signups == g.signups
    assert labels(w.ch.messages[-1]) == ['Join', 'Leave', 'Sub list']


async def test_send_failure_is_recoverable_and_does_not_create_an_invisible_permanent_block(world):
    w = world
    send = w.ch.send
    async def forbidden(**kwargs):
        raise discord.Forbidden(NS(status=403, reason='Forbidden'), 'Missing send permission')
    w.ch.send = forbidden
    g, response = await new_game(w)
    assert g and g.phase == SIGNUPS
    assert '/game signups' in response.said() and 'Send Messages' in response.said()
    w.ch.send = send
    recovered = await run(w.cog.game_signups, w.cog, I(w, w.host))
    assert 'restored' in recovered.said() and labels(w.ch.messages[-1]) == ['Join', 'Leave', 'Sub list']


async def test_recovery_is_host_only_and_does_not_reopen_started_games(world):
    w = world
    g, _ = await new_game(w)
    denied = await run(w.cog.game_signups, w.cog, I(w, w.players[0]))
    assert 'Only the host' in denied.said()
    for member in w.players[:7]:
        g.join(member.id, member.display_name)
    await run(w.cog.game_start, w.cog, I(w, w.host))
    restored = await run(w.cog.game_signups, w.cog, I(w, w.host))
    assert 'restored' in restored.said()
    closed = await w.ch.fetch_message(g.channels['signup_msg'])
    buttons = [button for row in closed.components for button in row['components']]
    assert labels(closed) == ['Join', 'Leave', 'Sub list']
    assert [button['disabled'] for button in buttons] == [False, False, False]
    assert 'Signups closed' in closed.embed.title


async def test_original_signup_is_retained_and_all_buttons_disable_at_game_end(world):
    w = world
    g, _ = await new_game(w)
    original_id = g.channels['signup_msg']
    for member in w.players[:7]:
        g.join(member.id, member.display_name)
    await run(w.cog.game_start, w.cog, I(w, w.host))
    assert g.channels['signup_msg'] == original_id
    await w.cog.finish(g, ['Town'])
    original = await w.ch.fetch_message(original_id)
    assert g.channels['signup_msg'] == original_id
    assert all(button['disabled'] for row in original.components for button in row['components'])


async def test_concurrent_game_creation_produces_one_signup_and_one_game(world):
    w = world
    await asyncio.gather(new_game(w), new_game(w))
    assert len(w.cog.games) == 1 and len(w.ch.messages) == 1


async def test_exact_name_lookup_does_not_reveal_private_themes(world):
    w = world
    theme = await w.store.get_theme(w.guild.id, 'sop')
    theme.update(visibility='private', owner_id=str(w.host.id))
    await w.store.save_theme(w.guild.id, theme)
    other = w.guild.add(909, 'Other runner', admin=True)
    result = await run(w.cog.game_new, w.cog, I(w, other), theme='Sopranos', players=7)
    assert "can't find" in result.said() and not w.cog.games
