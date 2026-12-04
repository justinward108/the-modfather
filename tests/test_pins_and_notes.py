from types import SimpleNamespace as NS

import discord
import pytest

from modfather.cog import GameCog, PlayerNotesModal
from modfather.engine import ENDED
from modfather.store import Store
from test_cog_flow import I, run, world, by_char
from test_secret_setups_and_assistants import start_game


async def test_announcements_and_final_votes_are_pinned_but_not_individual_votes(world):
    w = world
    g = await start_game(w)
    assert any('has begun' in text for text in w.ch.pinned)
    assert any('Day 1 has begun' in text for text in w.ch.pinned)
    original_pins = list(w.ch.pinned)
    target = by_char(g, 'Artie')
    voters = [p for p in g.living() if p.user_id != target.user_id]
    for p in voters[:3]:
        await run(w.cog.vote_cmd, w.cog, I(w, w.guild.get_member(p.user_id)), target=str(target.user_id))
    assert w.ch.pinned == original_pins
    await run(w.cog.votecount_cmd, w.cog, I(w, w.guild.get_member(voters[0].user_id)))
    assert w.ch.pinned == original_pins
    await run(w.cog.vote_cmd, w.cog, I(w, w.guild.get_member(voters[3].user_id)), target=str(target.user_id))
    final = [text for text in w.ch.pinned if 'Final vote count — Day 1' in text]
    assert len(final) == 1 and target.name in final[0]
    assert any('has been lynched' in text for text in w.ch.pinned)
    assert any('Night 1 has begun' in text for text in w.ch.pinned)


@pytest.mark.parametrize('how', ['deadline', 'host'])
async def test_final_vote_count_is_posted_for_no_lynch_or_deadline(world, how):
    w = world
    g = await start_game(w)
    await w.cog.do_lynch(g, None, 'Day ended', how)
    final = [text for text in w.ch.pinned if 'Final vote count' in text]
    assert len(final) == 1 and 'No one was lynched' in final[0]


async def test_game_ending_during_day_pins_final_results_once(world):
    w = world
    g = await start_game(w)
    await w.cog.finish(g, ['Town'])
    assert len([text for text in w.ch.pinned if 'Final vote count' in text]) == 1
    assert any('Game over' in text for text in w.ch.pinned)


async def test_night_death_reports_and_split_announcements_are_pinned_without_private_pins(world):
    w = world
    g = await start_game(w)
    p = by_char(g, 'Artie')
    g.kill(p.user_id, 'Night kill')
    await w.cog.announce_deaths(g, [p], 'Night is over')
    assert any('has died' in text for text in w.ch.pinned)
    before = len(w.ch.pinned)
    await w.cog.post(g, 'A' * 3700)
    assert len(w.ch.pinned) > before + 1
    await w.cog.tell_host(g, 'Private ruling')
    assert not w.cog.channel(g, 'host').pinned
    assert all(not w.cog.channel(g, f'player:{p.user_id}').pinned for p in g.players.values())


async def test_pin_permission_or_limit_failure_keeps_game_running_and_notifies_privately_once(world):
    w = world
    g = await start_game(w)
    async def failed_pin(reason=None):
        raise discord.Forbidden(NS(status=403, reason='Forbidden'), 'Pin permission missing')
    async def send(content=None, **kwargs):
        w.ch.sent.append(content)
        return NS(pin=failed_pin)
    w.ch.send = send
    await w.cog.post(g, 'First announcement')
    await w.cog.post(g, 'Second announcement')
    assert 'Second announcement' in w.ch.text()
    host_text = w.cog.channel(g, 'host').text()
    assert host_text.count('could not be pinned') == 1
    assert 'Pin Messages' not in w.ch.text()


async def test_notebook_exact_limit_and_stale_edits(world):
    w = world
    g = await start_game(w)
    uid = w.players[0].id
    assert await w.store.save_note(g.guild_id, g.id, uid, 'Game', 'x' * 4000, 0)
    assert not await w.store.save_note(g.guild_id, g.id, uid, 'Game', 'stale', 0)
    with pytest.raises(ValueError, match='4000'):
        await w.store.save_note(g.guild_id, g.id, uid, 'Game', 'x' * 4001, 1)
    note = await w.store.get_note(g.guild_id, g.id, uid)
    assert len(note['text']) == 4000 and note['revision'] == 1


async def test_notes_are_owner_only_not_in_role_rooms_or_game_snapshots(world):
    w = world
    g = await start_game(w)
    author = w.players[0]
    note = await w.cog.notebook_context(I(w, author))
    assert await w.store.save_note(g.guild_id, g.id, author.id, note['game_name'], 'MY SECRET PLAN', 0)
    mine = await run(w.cog.notes_view, w.cog, I(w, author))
    assert 'MY SECRET PLAN' in mine.said() and all(private for _, private in mine.out)
    for reader in (w.host, w.players[1]):
        other = await run(w.cog.notes_view, w.cog, I(w, reader), game_id=g.id)
        assert 'MY SECRET PLAN' not in other.said()
    assert 'MY SECRET PLAN' not in str(g.to_dict())
    assert all('MY SECRET PLAN' not in ch.text() for ch in w.guild.channels.values())


async def test_notes_survive_game_end_replacement_and_restart(world):
    w = world
    g = await start_game(w)
    author = w.players[0]
    await w.store.save_note(g.guild_id, g.id, author.id, g.theme['name'], 'Keep my theory', 0)
    g.replace(author.id, w.sub.id, w.sub.display_name)
    await w.cog.save(g)
    replacement = await w.cog.notebook_context(I(w, w.sub), g.id)
    assert replacement['text'] == ''
    assert (await w.cog.notebook_context(I(w, author), g.id))['text'] == 'Keep my theory'
    g.end(['Town'])
    await w.cog.save(g)
    restarted = GameCog(w.bot)
    await restarted.cog_load()
    assert not restarted.games
    restored = await restarted.notebook_context(I(w, author))
    assert restored['text'] == 'Keep my theory'
    view = await run(restarted.notes_view, restarted, I(w, author), game_id=g.id)
    assert 'Keep my theory' in view.said()


async def test_note_modal_save_clear_and_stale_modal_preserve_privacy(world):
    w = world
    g = await start_game(w)
    user = w.players[0]
    notebook = await w.cog.notebook_context(I(w, user))
    editor = I(w, user)
    await run(w.cog.notes_edit, w.cog, editor)
    modal = editor.modal
    assert modal.note_text.max_length == 4000
    modal.note_text._value = 'My investigation notes'
    submit = I(w, user)
    await modal.on_submit(submit)
    assert 'saved' in submit.said() and all(private for _, private in submit.out)
    await run(w.cog.notes_clear, w.cog, I(w, user))
    assert (await w.store.get_note(g.guild_id, g.id, user.id))['text'] == ''
    stale = I(w, user)
    await modal.on_submit(stale)
    assert 'not saved' in stale.said() and 'My investigation notes' in stale.said()
    assert (await w.store.get_note(g.guild_id, g.id, user.id))['text'] == ''


async def test_another_account_cannot_submit_someone_elses_note_modal(world):
    w = world
    g = await start_game(w)
    author = w.players[0]
    modal = PlayerNotesModal(w.cog, g.guild_id, author.id, await w.cog.notebook_context(I(w, author)))
    modal.note_text._value = 'Forged notes'
    intruder = I(w, w.players[1])
    await modal.on_submit(intruder)
    assert 'someone else' in intruder.said()
    assert await w.store.get_note(g.guild_id, g.id, author.id) is None


async def test_notebooks_are_isolated_between_servers_and_are_durable_on_disk(tmp_path):
    path = str(tmp_path / 'notes.db')
    store = Store(path)
    await store.open()
    await store.save_note(1, 'game', 10, 'First', 'Private first-server notes', 0)
    assert await store.get_note(2, 'game', 10) is None
    assert await store.get_note(1, 'game', 11) is None
    await store.close()
    store = Store(path)
    await store.open()
    assert (await store.get_note(1, 'game', 10))['text'] == 'Private first-server notes'
    await store.close()
