import pytest

from modfather import themes
from modfather.cog import GameCog
from modfather.engine import GameError
from test_cog_flow import I, run, world
from test_engine import started


async def test_private_design_picker_and_direct_start_are_protected(world):
    w = world
    private = await w.store.get_theme(w.guild.id, 'sop')
    private.update(visibility='private', owner_id=str(w.host.id))
    await w.store.save_theme(w.guild.id, private)
    other = w.guild.add(88, 'Other runner', admin=True)
    assert not await w.cog.ac_theme(I(w, other), '')
    assert await w.cog.ac_theme(I(w, w.host), '')
    inter = await run(w.cog.game_new, w.cog, I(w, other), theme='sop')
    assert "can't find that theme" in inter.said()
    assert not w.cog.games


async def test_private_game_host_controls_are_not_visible_to_another_runner(world):
    w = world
    g = started()
    g.host_id = w.host.id
    g.theme.update(visibility='private', owner_id=str(w.host.id))
    other = w.guild.add(88, 'Other runner', admin=True)
    with pytest.raises(GameError):
        await w.cog.require_host(I(w, other), g)
    await w.cog.require_host(I(w, w.host), g)
    g.channel_id = w.ch.id
    w.cog.games[g.id] = g
    assert not await w.cog.ac_claim_char(I(w, other), '')
    assert not await w.cog.ac_claim_role(I(w, other), '')


async def test_phase_drafts_preview_privately_and_post_only_at_transition(world):
    w = world
    g = started()
    g.host_id, g.guild_id, g.channel_id = w.host.id, w.guild.id, w.ch.id
    g.theme['settings']['auto_end'] = False
    w.cog.games[g.id] = g
    before = list(w.ch.sent)
    inter = await run(w.cog.host_announcement, w.cog, I(w, w.host),
                      phase='night', text='Night {day} at {theme}: {alive} remain')
    assert 'Preview' in inter.said() and all(private for _, private in inter.out)
    assert w.ch.sent == before
    assert g.announcement_drafts['night']
    await w.cog.begin_night(g)
    assert 'Night 1 at Test: 7 remain' in w.ch.text()
    assert 'Send night actions' in w.ch.text()
    assert 'night' not in g.announcement_drafts
    await run(w.cog.host_reveal, w.cog, I(w, w.host), player='1', mode='none')
    assert g.player(1).reveal_on_death == 'none'
    saved = (await w.store.active_games())[0]
    assert saved['players']['1']['reveal_on_death'] == 'none'


async def test_action_autocomplete_only_shows_own_remaining_choices(world):
    w = world
    g = started()
    g.channel_id = w.ch.id
    g.theme['slots'][0]['night_actions'] = [
        {'id': 'one', 'name':'One-off', 'ability':'kill', 'uses':1},
        {'id': 'jail', 'name':'Jailkeeper', 'ability':'jail', 'uses':None}]
    g.player(1).action_uses['one'] = 1
    w.cog.games[g.id] = g
    user = w.guild.add(1, 'Player')
    choices = await w.cog.ac_action(I(w, user), '')
    assert [c.value for c in choices] == ['jail']
    assert not await w.cog.ac_action(I(w, w.host), '')
