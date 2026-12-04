import copy

import pytest

from modfather import render, themes
from modfather.engine import Game, GameError
from test_engine import make_theme, started


def menu_theme():
    t = make_theme()
    t['slots'][2]['night_actions'] = [
        {'id': 'jail', 'name': 'Jailkeeper', 'ability': 'jail', 'uses': None},
        {'id': 'check', 'name': 'Alignment check', 'ability': 'investigate', 'uses': 2},
        {'id': 'shot', 'name': 'Emergency shot', 'ability': 'kill', 'uses': 1},
    ]
    return themes.validate(t)


def next_night(g):
    g.start_day()
    g.start_night()


def test_one_choice_per_night_separate_use_pools_and_free_switches():
    g = started(menu_theme())
    g.start_night()
    with pytest.raises(GameError, match='Choose an action'):
        g.submit_action(3, [6])
    g.submit_action(3, [6], action='shot')
    g.submit_action(3, [6], action='check')
    assert len(g.actions) == 1
    assert 6 not in dict(g.resolve_night()['deaths'])
    g.cancel_action(3, 'check')
    assert not g.actions and not g.player(3).action_uses
    g.submit_action(3, [6], action='check')
    g.apply_night(g.resolve_night())
    assert g.player(3).action_uses == {'check': 1}
    next_night(g)
    g.submit_action(3, [6], action='check')
    g.apply_night(g.resolve_night())
    next_night(g)
    with pytest.raises(GameError, match='no uses'):
        g.submit_action(3, [6], action='check')
    g.submit_action(3, [6], action='shot')
    g.apply_night(g.resolve_night())
    assert not g.player(6).alive
    next_night(g)
    with pytest.raises(GameError, match='no uses'):
        g.submit_action(3, [5], action='shot')
    g.submit_action(3, [5], action='jail')
    g.submit_action(5, [4])
    r = g.resolve_night()
    assert 5 in r['blocked'] and not r['deaths']
    g.apply_night(r)
    assert g.uses_remaining(g.player(3), g.action_options(g.player(3))[0]) is None


def test_usage_spent_on_block_and_preview_is_pure():
    t = menu_theme()
    t['slots'][6]['role_key'] = 'roleblocker'
    g = started(themes.validate(t))
    g.start_night()
    g.submit_action(3, [6], action='shot')
    g.submit_action(7, [3])
    before = g.to_dict()
    report = g.resolve_night()
    assert g.to_dict() == before
    assert not report['deaths']
    g.apply_night(report)
    assert g.player(3).action_uses['shot'] == 1
    with pytest.raises(GameError, match='already been applied'):
        g.apply_night(report)


def test_action_menu_persists_replacement_and_missing_actions():
    g = started(menu_theme())
    g.start_night()
    assert g.label(g.player(3)) in render.missing_actions(g)
    g.submit_action(3, [6], action='check')
    assert g.label(g.player(3)) not in render.missing_actions(g)
    p = g.replace(3, 55, 'Replacement')
    assert '55:check' in g.actions
    g = Game.from_dict(g.to_dict())
    g.apply_night(g.resolve_night())
    assert g.player(55).action_uses == {'check': 1}
    assert p.replaced == [3]


def test_faction_carrier_cannot_also_take_personal_action():
    t = menu_theme()
    t['slots'][2]['faction'] = 'Mafia'
    g = started(themes.validate(t))
    g.start_night()
    g.submit_action(3, [6], action='shot')
    g.submit_faction_kill(3, 5)
    assert not g.actions
    g.submit_action(3, [6], action='jail')
    assert not g.faction_kills


def test_per_player_reveal_preserves_other_flips_and_no_stats_leak():
    g = started()
    g.set_reveal(1, 'none')
    g.kill(1, 'Killed')
    g.kill(2, 'Killed')
    assert g.flip_text(g.player(1)) == 'Tony'
    assert 'Mafia' in g.flip_text(g.player(2))
    assert not g.faction_known(0, False)
    assert g.faction_known(1, False)
    assert g.faction_known(0, True)
    g.claim(3, role='Godfather')
    assert 'Godfather' not in g.counterclaims()['roles']
    g = Game.from_dict(g.to_dict())
    assert g.flip_text(g.player(1)) == 'Tony'
    with pytest.raises(GameError):
        g.set_reveal(1, 'role')


def test_slot_reveal_can_override_hidden_theme_and_freezes_at_death():
    t = make_theme(reveal_on_death='none')
    t['slots'][0]['reveal_on_death'] = 'role'
    g = started(themes.validate(t))
    g.kill(1, 'Killed')
    assert 'Godfather' in g.flip_text(g.player(1))
    g.theme['slots'][0]['reveal_on_death'] = 'none'
    assert 'Godfather' in g.flip_text(g.player(1))


def killer_game(policy, goal=2):
    t = make_theme(extra_slots=[{'character':'SK', 'role_key':'serial_killer', 'faction':'Third Party',
                                 'killer_win':policy, 'kill_goal':goal}])
    return started(t, 8)


def test_sole_survivor_is_not_a_one_on_one_win():
    g = killer_game('sole_survivor')
    for uid in (1, 2, 3, 4, 5, 7):
        g.kill(uid, 'test')
    assert g.check_win() is None
    g.kill(6, 'test')
    assert g.check_win() == [g.label(g.player(8))]


def test_kill_goal_only_credits_successful_personal_kills():
    g = killer_game('kill_goal')
    g.start_night()
    g.submit_action(8, [6])
    g.submit_action(3, [6])
    g.apply_night(g.resolve_night())
    assert g.player(8).kill_count == 0
    next_night(g)
    g.submit_action(8, [6])
    g.apply_night(g.resolve_night())
    assert g.player(8).kill_count == 1 and g.check_win() is None
    g = Game.from_dict(g.to_dict())
    next_night(g)
    g.submit_action(8, [4])
    g.apply_night(g.resolve_night())
    assert g.check_win() == [g.label(g.player(8))]


def test_bodyguard_death_counts_and_dead_killer_does_not_win():
    g = killer_game('kill_goal', 1)
    g.start_night()
    g.submit_action(8, [6])
    g.submit_action(7, [6])
    g.submit_action(5, [8])
    r = g.resolve_night()
    g.apply_night(r)
    assert not g.player(7).alive and not g.player(8).alive
    assert g.player(8).kill_count == 1
    assert g.check_win() != [g.label(g.player(8))]


@pytest.mark.parametrize('bad', [0, -1, 1.5, True, 'abc'])
def test_action_use_validation(bad):
    t = menu_theme()
    t['slots'][2]['night_actions'][1]['uses'] = bad
    with pytest.raises(themes.ThemeError):
        themes.validate(t)


def test_duplicate_actions_rejected_and_many_actions_supported():
    t = menu_theme()
    t['slots'][2]['night_actions'] *= 2
    with pytest.raises(themes.ThemeError, match='unique'):
        themes.validate(t)
    t['slots'][2]['night_actions'] = [
        {'id': f'check_{i}', 'name': f'Check {i}', 'ability':'investigate', 'uses':i+1}
        for i in range(40)]
    g = started(themes.validate(t))
    assert len(g.action_options(g.player(3))) == 40


def test_announcement_formatting_is_restricted_and_preserves_literal_braces():
    assert themes.render_announcement('Day {day}: {{Hello}} {theme}', {'day':2, 'theme':'Town'}) == 'Day 2: {Hello} Town'
    for bad in ('{player.role}', '{day.__class__}', '{day:>999999}', '{day!r}', '{', '{}'):
        with pytest.raises(themes.ThemeError):
            themes.announcement_template(bad)


def test_old_save_defaults_remain_compatible():
    g = started()
    d = g.to_dict()
    for key in ('announcement_drafts', 'applied_nights'):
        d.pop(key)
    for p in d['players'].values():
        for key in ('action_uses', 'action_last_targets', 'kill_count', 'reveal_on_death', 'death_reveal'):
            p.pop(key)
    g = Game.from_dict(copy.deepcopy(d))
    assert g.player(3).action_uses == {} and g.reveal_mode(g.player(3)) == 'role'
    g.start_night()
    g.submit_action(3, [6])
    assert '3' in g.actions


def test_non_killer_cannot_receive_an_automatic_kill_goal():
    t = make_theme()
    t['slots'][2]['killer_win'] = 'kill_goal'
    with pytest.raises(themes.ThemeError, match='killing third-party'):
        themes.validate(t)
