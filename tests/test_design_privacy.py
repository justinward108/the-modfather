import pytest
from aiohttp.test_utils import TestClient, TestServer

from modfather import themes, web
from modfather.store import Store
from test_web import SAMPLE, login


class Runners:
    async def can_manage(self, uid, gid):
        return uid in (1, 2) and gid == 111

    async def manageable_guilds(self, uid):
        return [{'id':'111', 'name':'Server', 'icon':None}] if uid in (1, 2) else []


@pytest.fixture
async def runners(tmp_path):
    store = Store(str(tmp_path / 'privacy.db'))
    await store.open()
    clients = [TestClient(TestServer(web.make_app(store, Runners()))) for _ in range(2)]
    for uid, client in enumerate(clients, 1):
        await client.start_server()
        login(client, uid)
    yield clients[0], clients[1], store
    for client in clients:
        await client.close()
    await store.close()


async def test_private_theme_is_owner_only_on_all_crud_routes(runners):
    owner, other, store = runners
    response = await owner.post('/api/guilds/111/themes', json={**SAMPLE, 'visibility':'private', 'owner_id':'2'})
    assert response.status == 201
    theme = await response.json()
    assert theme['owner_id'] == '1'  # client cannot forge ownership
    url = '/api/guilds/111/themes/' + theme['id']
    assert (await other.get('/api/guilds/111/themes')).status == 200
    assert await (await other.get('/api/guilds/111/themes')).json() == []
    for method, kwargs in [('get', {}), ('put', {'json':{**theme, 'owner_id':'2', 'visibility':'shared'}}),
                           ('delete', {'json':{}})]:
        assert (await getattr(other, method)(url, **kwargs)).status == 404
    assert (await owner.get(url)).status == 200
    assert (await store.get_theme(111, theme['id']))['visibility'] == 'private'
    theme['visibility'] = 'shared'
    assert (await owner.put(url, json=theme)).status == 200
    assert (await other.get(url)).status == 200
    theme['owner_id'] = '2'
    theme['visibility'] = 'private'
    assert (await other.put(url, json=theme)).status == 403


async def test_shared_collaboration_preserves_owner_and_legacy_themes_need_copy(runners):
    owner, other, store = runners
    t = await (await owner.post('/api/guilds/111/themes', json=SAMPLE)).json()
    url = '/api/guilds/111/themes/' + t['id']
    t['name'] = 'Collaborative edit'
    t['owner_id'] = '2'
    result = await other.put(url, json=t)
    assert result.status == 200
    assert (await result.json())['owner_id'] == '1'
    legacy = themes.validate({**SAMPLE, 'id':'legacy'})
    await store.save_theme(111, legacy)
    result = await owner.put('/api/guilds/111/themes/legacy', json={**legacy, 'visibility':'private'})
    assert result.status == 403
    copied = await owner.post('/api/guilds/111/themes', json={**legacy, 'visibility':'private'})
    assert copied.status == 201
    assert (await copied.json())['owner_id'] == '1'


async def test_new_theme_options_round_trip_and_preview(runners):
    owner, _, _ = runners
    sample = {**SAMPLE, 'announcements':{'day':'Day {day}: {alive} alive in {theme}', 'night':'Good night'},
              'slots':[dict(s) for s in SAMPLE['slots']]}
    sample['slots'][2].update(reveal_on_death='none', night_actions=[
        {'id':'jail', 'name':'Jailkeeper', 'ability':'jail', 'uses':None},
        {'id':'peek', 'name':'Peek', 'ability':'investigate', 'uses':7}])
    result = await owner.post('/api/guilds/111/themes', json=sample)
    assert result.status == 201
    data = await result.json()
    fetched = await (await owner.get('/api/guilds/111/themes/' + data['id'])).json()
    assert fetched['slots'][2]['night_actions'][1]['uses'] == 7
    assert fetched['slots'][2]['reveal_on_death'] == 'none'
    preview = await owner.post('/api/announcement-preview', json={'text':sample['announcements']['day'], 'theme':'Sopranos'})
    assert (await preview.json())['preview'] == 'Day 2: 7 alive in Sopranos'
    bad = await owner.post('/api/announcement-preview', json={'text':'{role.secret}'})
    assert bad.status == 400


async def test_private_game_summaries_are_not_listed_to_other_runners(runners):
    from test_engine import started
    owner, other, store = runners
    game = started()
    game.guild_id, game.host_id = 111, 1
    game.theme.update(visibility='private', owner_id='1')
    await store.save_game(game.to_dict(), True)
    assert len(await (await owner.get('/api/guilds/111/games')).json()) == 1
    assert await (await other.get('/api/guilds/111/games')).json() == []
