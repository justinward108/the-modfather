from unittest.mock import AsyncMock

import pytest

from modfather import learning
from test_cog_flow import world, I, run
from test_secret_setups_and_assistants import start_game


def test_all_cards_have_valid_controls_topics_and_practice_feedback():
    assert len({lesson.key for lesson in learning.LESSONS})==len(learning.LESSONS)==10
    for index,lesson in enumerate(learning.LESSONS):
        for answer in (None,0,1,2):
            embed,view=learning.page(123,index,answer)
            assert len(embed)<6000
            components=view.to_components()
            assert len(components)==5
            ids=[item["custom_id"] for row in components for item in row["components"] if "custom_id" in item]
            assert len(ids)==len(set(ids))
            for row in components:
                for item in row["components"]:
                    if "custom_id" in item:
                        assert item["custom_id"].startswith("learn:123:") and len(item["custom_id"])<=100
            if answer is not None:
                assert embed.fields[-1].name==("✓ That's right" if answer==lesson.correct else "Try again")
                assert embed.fields[-1].value==(lesson.explanation if answer==lesson.correct else lesson.hint)
    _,first=learning.page(123,0)
    assert next(c for c in first.children if getattr(c,"label",None)=="Back").disabled
    _,last=learning.page(123,len(learning.LESSONS)-1)
    assert next(c for c in last.children if getattr(c,"label",None)=="Next").disabled


async def test_learn_requires_no_game_and_starts_privately(world):
    w=world
    result=await run(w.cog.learn_cmd,w.cog,I(w,w.players[0]),topic="mafia")
    assert result.out[-1][1] is True
    assert "Playing Mafia" in result.said()
    assert not w.cog.games and not w.ch.sent


async def test_navigation_answer_topic_and_other_user_check(world):
    w=world;member=w.players[0];uid=member.id
    inter=I(w,member,data={"custom_id":f"learn:{uid}:0:answer0"})
    inter.response.edit_message=AsyncMock()
    await w.cog.on_interaction(inter)
    assert inter.response.edit_message.call_args.kwargs["embed"].fields[-1].name=="Try again"
    inter=I(w,member,data={"custom_id":f"learn:{uid}:0:answer1"})
    inter.response.edit_message=AsyncMock()
    await w.cog.on_interaction(inter)
    assert inter.response.edit_message.call_args.kwargs["embed"].fields[-1].name=="✓ That's right"
    inter=I(w,member,data={"custom_id":f"learn:{uid}:1:open"})
    inter.response.edit_message=AsyncMock()
    await w.cog.on_interaction(inter)
    assert "Daytime" in inter.response.edit_message.call_args.kwargs["embed"].title
    inter=I(w,member,data={"custom_id":f"learn:{uid}:1:topic","values":["5"]})
    inter.response.edit_message=AsyncMock()
    await w.cog.on_interaction(inter)
    assert "independent" in inter.response.edit_message.call_args.kwargs["embed"].title
    denied=I(w,w.players[1],data={"custom_id":f"learn:{uid}:0:open"})
    await w.cog.on_interaction(denied)
    assert "someone else's" in denied.said() and denied.out[-1][1] is True


@pytest.mark.parametrize("suffix", ["broken", "99:open", "0:answer9", "0:unknown", "-1:open"])
async def test_malformed_or_stale_controls_are_actionable(world,suffix):
    w=world;member=w.players[0]
    cid="learn:broken" if suffix=="broken" else f"learn:{member.id}:{suffix}"
    result=I(w,member,data={"custom_id":cid})
    await w.cog.on_interaction(result)
    assert "/learn" in result.said() and result.out[-1][1] is True


async def test_lessons_do_not_read_or_mutate_running_game(world):
    w=world;g=await start_game(w)
    before=g.to_dict()
    public=list(w.ch.sent)
    await run(w.cog.learn_cmd,w.cog,I(w,w.players[0]),topic="night")
    uid=w.players[0].id
    for index,lesson in enumerate(learning.LESSONS):
        inter=I(w,w.players[0],data={"custom_id":f"learn:{uid}:{index}:answer{lesson.correct}"})
        inter.response.edit_message=AsyncMock()
        await w.cog.on_interaction(inter)
    assert g.to_dict()==before and w.ch.sent==public
