import copy

import pytest

from modfather import render, themes
from modfather.engine import Game, GameError
from test_engine import make_theme, started
from test_web import client, login, SAMPLE


def custom_theme():
    t = make_theme()
    t['custom_roles'] = [{'key':'custom_agent', 'name':'Agent', 'ability':'manual',
                          'description':'Choose a nightly operation.', 'night_actions':[
        {'id':'block', 'name':'Detain', 'ability':'block', 'uses':None},
        {'id':'kill', 'name':'Assassinate', 'ability':'kill', 'uses':1},
        {'id':'protect', 'name':'Rescue', 'ability':'protect', 'uses':2},
    ]}]
    for index in (2, 3):
        t['slots'][index]['role_key'] = 'custom_agent'
    return themes.validate(t)


def test_inherited_custom_actions_are_automatically_resolved_one_choice_per_night():
    g = started(custom_theme())
    g.start_night()
    g.submit_action(3, [5], action='block')
    g.submit_action(5, [6])
    report = g.resolve_night()
    assert 5 in report['blocked'] and not report['deaths'] and not report['manual']
    g.submit_action(3, [1], action='kill')
    report = g.resolve_night()
    assert 1 in dict(report['deaths']) and 6 in dict(report['deaths'])
    assert 5 not in report['blocked'] and not report['manual']
    g.apply_night(report)
    assert g.player(3).action_uses == {'kill':1}
    assert g.uses_remaining(g.player(4), g.action_options(g.player(4))[1]) == 1
    g.start_day()
    g.start_night()
    with pytest.raises(GameError, match='no uses'):
        g.submit_action(3, [2], action='kill')
    g.submit_action(3, [4], action='protect')
    g.submit_faction_kill(2, 4)
    report = g.resolve_night()
    assert not report['deaths'] and not report['manual']


def test_custom_actions_are_inherited_without_making_character_copies():
    t = custom_theme()
    assert not t['slots'][2]['night_actions']
    t['custom_roles'][0]['night_actions'][0]['uses'] = 7
    g = started(themes.validate(t))
    assert g.action_options(g.player(3))[0]['uses'] == 7
    g.start_night()
    g.submit_action(3, [6], action='protect')
    g.apply_night(g.resolve_night())
    restored = Game.from_dict(g.to_dict())
    assert restored.player(3).action_uses['protect'] == 1
    assert restored.uses_remaining(restored.player(3), restored.action_options(restored.player(3))[2]) == 1
    assert 'Night actions' in dict(render.role_card(restored, restored.player(3))['fields'])


def test_character_menu_overrides_custom_defaults_and_manual_is_explicit():
    t = custom_theme()
    t['slots'][2]['night_actions'] = [{'id':'host', 'name':'Special mission', 'ability':'manual', 'uses':1}]
    g = started(themes.validate(t))
    g.start_night()
    with pytest.raises(GameError, match='not one of'):
        g.submit_action(3, [6], action='kill')
    g.submit_action(3, [6], note='special ruling', action='host')
    assert 'Special mission' in g.resolve_night()['manual'][0]['text']
    assert len(g.action_options(g.player(4))) == 3


def test_custom_killer_can_have_non_kill_first_action_and_kill_goal():
    t = custom_theme()
    t['slots'][2].update(faction='Third Party', killer_win='kill_goal', kill_goal=1)
    g = started(themes.validate(t))
    g.start_night()
    g.submit_action(3, [6], action='kill')
    g.apply_night(g.resolve_night())
    assert g.check_win() == [g.label(g.player(3))]


@pytest.mark.parametrize('change', [
    {'ability':'invented'}, {'uses':0}, {'uses':1.5}, {'id':'default'}, {'name':''}])
def test_invalid_custom_action_settings_rejected(change):
    t = custom_theme()
    t['custom_roles'][0]['night_actions'][0].update(change)
    with pytest.raises(themes.ThemeError):
        themes.validate(t)


async def test_custom_action_menu_survives_dashboard_save_and_reload(client):
    c, _ = client
    login(c, 1)
    sample = copy.deepcopy(SAMPLE)
    sample['custom_roles'] = custom_theme()['custom_roles']
    sample['slots'][1]['role_key'] = 'custom_agent'
    result = await c.post('/api/guilds/111/themes', json=sample)
    assert result.status == 201
    t = await result.json()
    fetched = await (await c.get('/api/guilds/111/themes/' + t['id'])).json()
    assert fetched['custom_roles'][0]['night_actions'] == sample['custom_roles'][0]['night_actions']
    assert not fetched['slots'][1]['night_actions']
