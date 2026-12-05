"""Private, stateless Mafia lessons. Never reads or changes a live game."""
from dataclasses import dataclass

import discord


GUIDE_URL = "https://github.com/justinward108/the-modfather/blob/main/docs/PLAYER_GUIDE.md"


@dataclass(frozen=True)
class Lesson:
    key: str
    title: str
    text: str
    question: str
    answers: tuple[str, str, str]
    correct: int
    explanation: str
    hint: str


LESSONS = (
    Lesson("basics", "Your secret identity",
        "Mafia is a game of discussion and hidden teams. Your **character** is your fictional identity, "
        "your **role** is what you can do, and your **faction** is whose win you seek. "
        "A familiar fictional hero can belong to any faction. Read `/role` privately and ask the GM about unclear rules. "
        "This guide uses made-up situations, never your actual assignment.",
        "Your character is a famous hero. What tells you which side you play?",
        ("The original story", "The faction and win condition in my PM", "Who seems nicest"), 1,
        "Your private role message defines your allegiance. The theme's fiction is flavor, not proof of alignment.",
        "Character, role and faction are separate. Look for the stated win condition."),
    Lesson("day", "Daytime and voting",
        "During day, ask questions, explain your reads and vote for a real Discord participant with `/vote`. "
        "Use `/unvote` to withdraw and `/votecount` to check the threshold. A majority can end the day immediately. "
        "At deadline, plurality and the GM's tie rules apply. A vote is a game decision, not a personal attack.",
        "Practice only: nine living players each have one vote, with no threshold modifiers. How many votes make a majority?",
        ("Four", "Nine", "Five"), 2,
        "Five is more than half of nine. Special vote weights or threshold modifiers can change this—read the live count in a real game.",
        "A majority must be more than half, not exactly half rounded down."),
    Lesson("night", "Night actions and limited uses",
        "At night, use `/abilities` to see choices and remaining uses. Submit with `/action`; a new choice "
        "replaces the old one until actions close. Choose **one action per night**, including carrying a shared faction kill. "
        "One-use means one attempt across the game. It is spent when the GM applies the night, even if blocked. "
        "Two-target abilities are one action aimed at two people.",
        "You have unlimited Jail plus a one-use investigation. What may you choose tonight?",
        ("Jail or investigation", "Both because their use pools differ", "Neither until I have used every other action"), 0,
        "They are alternatives. Separate use pools do not give extra nightly choices. A preview or cancelled choice spends nothing.",
        "Count nightly choices separately from the number of abilities on your menu."),
    Lesson("town", "Playing Town—even without powers",
        "Town usually seeks to eliminate Mafia and killing threats. Most Town players do not know their teammates. "
        "Compare explanations and votes, ask useful questions and revise your opinions. "
        "**Vanilla Townie** has no night action but still has discussion and a vote. "
        "Investigative results can be affected by other mechanics; a visitor is not automatically a killer.",
        "You are a Vanilla Townie. What is a useful contribution?",
        ("Invent a night result to seem helpful", "Stay silent because I have no action", "Explain a vote and ask about an inconsistency"), 2,
        "Discussion and votes decide games. A Vanilla Townie does not need to invent a night action or result to matter.",
        "A lack of powers does not remove your ability to reason, question or vote."),
    Lesson("mafia", "Playing Mafia as a team",
        "Mafia is a legitimate game side: work toward your PM's win condition while participating in daytime discussion. "
        "Coordinate only in approved faction spaces. If you have a shared kill, choose one carrier. "
        "The carrier uses `/factionkill` and spends their one nightly choice. Another teammate can perform a personal action. "
        "Legal bluffing never permits fake GM messages, harassment or prohibited outside communication.",
        "One teammate can roleblock, another has no personal action. You want a block and the shared kill tonight. How?",
        ("Roleblocker does both", "Other teammate carries the kill; roleblocker blocks", "Each submits a separate faction kill"), 1,
        "The non-blocking teammate carries the shared kill. Multiple kill submissions do not create extra faction kills.",
        "Carrying the shared kill counts as that member's one action."),
    Lesson("independent", "Third Party and independent goals",
        "Third Party is a category, not one allied team. Read your own objective. "
        "An independent killer may need sole survival or a successful personal-kill total while alive. "
        "Survivor, Jester and custom wins can instead require GM adjudication. "
        "Do not assume rules from another Mafia game apply, or that every neutral is your teammate.",
        "Your PM requires three successful personal kills while you are alive. A protected target survives your attack. Does that attempt count?",
        ("No—the kill did not succeed", "Yes—sending an action is enough", "Yes—every faction kill counts too"), 0,
        "A successful-kill goal counts actual qualifying personal kills, not blocked/protected attempts, shared faction kills or host kills.",
        "Notice the words 'successful' and 'personal' in the win condition."),
    Lesson("claims", "Claims are statements, not proof",
        "A **read** is your opinion about alignment. A **claim** is a player's stated character or role. "
        "Use `/claim`, `/unclaim` and `/claims` to record or read these statements. "
        "The bot does not check them against the secret roster. A counterclaim is something to investigate, not automatic proof. "
        "Follow your GM's rules about quoting or showing role PMs.",
        "Two players claim Cop and the bot highlights the overlap. What have you learned?",
        ("The bot confirmed exactly one Cop exists", "Both players must be Mafia", "Their stated claims overlap; the setup is unconfirmed"), 2,
        "The warning describes public statements. It does not disclose hidden role counts or certify either claim.",
        "The bot records what players say rather than validating their story against the setup."),
    Lesson("death", "Death, returns and substitutes",
        "When you die, stop living-game discussion, votes and actions. Do not coach living players without explicit permission. "
        "Only a character with an assigned resurrection power returns automatically: once, at the next dawn after an eligible death. "
        "While awaiting it, no actions, assistance or dead chat. Other dead players remain dead unless the GM intervenes. "
        "Join after game start adds a substitute volunteer; the GM must approve any replacement.",
        "You have no resurrection power and died last night. What should you do at dawn?",
        ("Start voting again automatically", "Remain dead and follow the GM's rules", "Click Join to reclaim my living slot"), 1,
        "Ordinary death does not schedule resurrection. Join is a sub-list entry, not permission to return. Ask the GM about any uncertainty.",
        "An automatic return requires a power explicitly assigned to that character."),
    Lesson("fairplay", "Notes, boundaries and asking for help",
        "Use `/notes edit` for a private notebook of up to 4,000 characters per game; `/notes view` reads it. "
        "The player–GM room is different: the GM and assigned helpers can see it. "
        "Keep discussion in allowed channels, respect deadlines and follow the GM's policy on screenshots, AI and outside help. "
        "If someone gets personal or you need to leave, contact the GM; `/quit` requests a replacement.",
        "You are confused by your role message. What is the best first step?",
        ("Ask the GM privately", "Post the whole PM publicly for advice", "Ask an unrelated player outside approved channels"), 0,
        "The GM can clarify your rules privately. Being new is fine; you are not expected to know hidden mechanics.",
        "Choose the route that clarifies the rules without exposing private game information."),
    Lesson("practice", "Practice: the day has ended",
        "Final scenario: you are about to explain a new suspicion, but another player casts the majority vote "
        "and the bot announces the day is over. The game channel locks. "
        "You can still prepare your thoughts in your own notebook. At night, submit only an action your role actually permits "
        "and wait for the GM to apply the results. This is practice only—no votes or actions here are real.",
        "Your Discord permissions still let you type after the lock. What do you do?",
        ("Finish the argument quickly", "Move it to an unauthorized DM", "Stop discussing and wait for the appropriate phase"), 2,
        "Correct. Ability to bypass a lock is not permission to keep discussing. You've reviewed the beginner lessons! "
        "You can revisit any topic or open the full guide. In a real game, your GM's rules and your PM take priority.",
        "A phase ending applies to everyone, even if someone's Discord permissions bypass the lock."),
)


def page(owner: int, index: int, answer: int | None = None):
    lesson = LESSONS[index]
    embed = discord.Embed(title=f"Learn Mafia · {lesson.title}", description=lesson.text, color=0xC8423B)
    embed.add_field(name="Try it — private practice", value=lesson.question, inline=False)
    if answer is not None:
        correct = answer == lesson.correct
        embed.add_field(name="✓ That's right" if correct else "Try again",
                        value=lesson.explanation if correct else lesson.hint, inline=False)
        embed.color = 0x58B368 if correct else 0xE0A43A
    embed.set_footer(text=f"Lesson {index+1}/{len(LESSONS)} · No live game is read or changed · /learn to reopen")
    view = discord.ui.View(timeout=None)
    select = discord.ui.Select(placeholder="Jump to a topic", custom_id=f"learn:{owner}:{index}:topic",
                               options=[discord.SelectOption(label=l.title,value=str(i),default=i==index) for i,l in enumerate(LESSONS)], row=0)
    view.add_item(select)
    for i, label in enumerate(lesson.answers):
        view.add_item(discord.ui.Button(label=label[:80], custom_id=f"learn:{owner}:{index}:answer{i}",
                                       style=discord.ButtonStyle.secondary, row=i+1))
    for label, destination, disabled, action in (("Back",index-1,index==0,"back"), ("Next",index+1,index==len(LESSONS)-1,"next"), ("Start over",0,False,"restart")):
        view.add_item(discord.ui.Button(label=label, custom_id=f"learn:{owner}:{max(0,min(destination,len(LESSONS)-1))}:{action}",
                                       style=discord.ButtonStyle.primary, disabled=disabled, row=4))
    view.add_item(discord.ui.Button(label="Full player guide", url=GUIDE_URL, row=4))
    return embed, view


async def handle(inter, custom_id: str):
    """Owner-checked stateless component handling keeps old lesson cards usable after restart."""
    try:
        prefix, owner, index, action = custom_id.split(":")
        owner, index = int(owner), int(index)
        if owner != inter.user.id:
            await inter.response.send_message("This is someone else's private lesson. Run `/learn` to open your own.", ephemeral=True)
            return
        if prefix != "learn" or not 0 <= index < len(LESSONS):
            raise ValueError()
        answer = None
        if action == "topic":
            index = int(inter.data["values"][0])
            if not 0 <= index < len(LESSONS): raise ValueError()
        elif action.startswith("answer"):
            answer = int(action.removeprefix("answer"))
            if answer not in (0,1,2): raise ValueError()
        elif action not in ("open","back","next","restart"):
            raise ValueError()
        embed, view = page(owner,index,answer)
        await inter.response.edit_message(embed=embed,view=view)
    except (ValueError, KeyError, IndexError, TypeError):
        await inter.response.send_message("That lesson control is out of date. Run `/learn` to open a fresh guide.", ephemeral=True)
