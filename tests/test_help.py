from unittest.mock import AsyncMock

from modfather import helptext
from test_cog_flow import world,I,run


def test_help_covers_every_registered_command_with_valid_cards(world):
    cog=world.cog
    commands=helptext.commands(cog)
    assert len({c.qualified_name for c in commands})==len(commands)
    assert all(helptext.category(c.qualified_name) in helptext.TOPICS for c in commands)
    for topic in helptext.TOPICS:
        embed,view=helptext.page(cog,123,topic)
        assert len(embed)<6000 and all(len(f.value)<=1024 for f in embed.fields)
        assert view.to_components()[0]["components"][0]["custom_id"]=="help:123"
    for command in commands:
        embed,_=helptext.page(cog,123,command=command.qualified_name)
        assert embed.title.endswith("/"+command.qualified_name)
        assert len(embed)<6000 and len(embed.fields)<=25
        assert all(len(f.value)<=1024 for f in embed.fields)
        assert all(p.display_name in embed.fields[0].value for p in command.parameters)
    assert "couldn't find" in helptext.page(cog,123,command="unknown")[0].description


async def test_help_private_without_game_and_specific_command(world):
    w=world
    result=await run(w.cog.help_cmd,w.cog,I(w,w.players[0]))
    assert result.out[-1][1] is True and "Help" in result.said()
    result=await run(w.cog.help_cmd,w.cog,I(w,w.players[0]),command="host editaction")
    assert "host editaction" in result.said() and result.out[-1][1] is True
    assert not w.cog.games and not w.ch.sent
    options=await w.cog.ac_help_command(I(w,w.players[0]),"cohost")
    assert [c.value for c in options]==["game cohost"]


async def test_help_topic_navigation_and_owner_checks(world):
    w=world;member=w.players[0]
    result=I(w,member,data={"custom_id":f"help:{member.id}","values":["gm"]})
    result.response.edit_message=AsyncMock()
    await w.cog.on_interaction(result)
    assert "GM controls" in result.response.edit_message.call_args.kwargs["embed"].title
    denied=I(w,w.players[1],data={"custom_id":f"help:{member.id}","values":["gm"]})
    await w.cog.on_interaction(denied)
    assert "own private" in denied.said() and denied.out[-1][1] is True
    stale=I(w,member,data={"custom_id":f"help:{member.id}","values":["missing"]})
    await w.cog.on_interaction(stale)
    assert "fresh" in stale.said() and stale.out[-1][1] is True
