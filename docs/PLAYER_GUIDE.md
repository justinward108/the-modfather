# A beginner’s guide to themed Mafia

You do not need to know the story, memorize every role or be a confident actor to play. Read your private role message, ask the GM questions privately and help make the game enjoyable for everyone.

This guide explains games hosted with **The Modfather**. Your GM’s posted rules and your own role message decide the details of your particular game. Examples here do not reveal the roles in any real game.

**Prefer learning by doing? Run `/learn` in Discord.** It opens a private interactive guide with short lessons and practice questions. Use Back/Next, Start over, or the topic menu to cover basics, voting, nights, Town, Mafia, independent goals, claims, death and fair play. Answers give private explanations and you can try again. These are fictional exercises: they never read your real role, cast a real vote, submit an action or cost AI credit. The optional `topic` field opens a particular lesson directly. Progress stays in the open lesson card rather than a permanent score; run `/learn` again whenever you want to restart. Lessons do not require joining a game.

## What is Mafia?

Mafia is a game of discussion, hidden information and deduction. Each real player receives a secret character, role and faction. The group tries to work out whom to trust while different factions pursue different goals.

**Character** means your fictional identity: a rebel pilot, a detective in a mystery, a wizard, or someone from the game’s chosen story. **Role** means what you can do. **Faction** means whose victory you are working toward. These are different things. A familiar hero is not automatically Town, and a fictional villain is not automatically Mafia.

The starting role list is secret. You are meant to learn through discussion, results, claims and deaths. The bot does not publicly list every role when the game begins.

The **GM** is the host and referee. Ask them about ambiguous rules, inaccessible channels, mistakes or uncomfortable interactions. Deception within the game is normal; personal abuse is not.

## Joining and reading your role

1. Find the public signup post and press **Join**. If the game is full or already running, this puts you on the substitute list instead of giving you a live role.
2. Wait for the GM to start the game. You will receive your role privately, and the bot creates the relevant game rooms.
3. Use `/role` if you need to retrieve your role message, including if a DM did not arrive.
4. Identify your faction, win condition, actions, restrictions and any teammates listed in the message.
5. Use `/abilities` to see your available actions and remaining uses. Ask the GM privately if the role message and action list seem inconsistent.

Do not post a screenshot of your private role message to prove your alignment. Follow the GM’s rules on quoting PMs, sharing screenshots, outside communication and role claims. Many games forbid forms of proof that undermine the intended mystery.

You may have a private player–GM channel as well as bot DMs. That room is not an entirely personal notebook: the GM and any assistant explicitly assigned to help you can see it. Use `/notes` for your own private notebook.

## The day and night cycle

| Phase | What you do |
| --- | --- |
| Day | Discuss, ask questions, make reads and vote on whom to eliminate. |
| Night | Stop public game discussion and submit any allowed private action before the deadline. |
| Dawn | The GM applies night results, deaths and any scheduled returns, then opens the next day. |

A **lynch** is the daytime elimination chosen by the vote. The term describes a game event. A **night kill** is an attack resolved during the night. Protection and other effects can prevent some attacks.

When a player reaches the required majority, the day can end immediately. Stop posting as soon as the day is over, even if you can still type. The bot locks the game channel; being able to bypass a lock is not permission to keep discussing the game.

If the day reaches its deadline without a majority, the bot resolves the leading vote under the game’s rules. Ties and No Lynch depend on the setup. Always read the current deadline and the GM’s voting rules.

Night’s deadline closes actions. Dawn may come later because the GM must check and apply the results. A delay does not mean you should post night speculation in public or keep changing an action after it has closed.

## Playing Town

Town usually wins by eliminating the Mafia and other killing threats. Most Town players do not begin knowing one another’s alignments. Your job is to solve the game together without assuming everyone who disagrees with you is an enemy.

Start with simple, useful contributions:

- Ask someone why they suspect a player or changed their vote.
- Explain your own vote in a sentence or two.
- Compare what players said earlier with what they say after new information appears.
- Reconsider a read when the evidence changes. Being wrong is part of playing.

**A Vanilla Townie is a full role.** It has no night action, but still has discussion, a vote and the ability to notice contradictions. You do not need a special power to decide a game. Your vote matters as much as another ordinary vote.

If you have a power role, read its actual wording. An alignment check is not necessarily a perfect truth detector; some mechanics alter results. A Watcher sees visitors, while a Tracker follows someone’s visits. Visiting a victim does not automatically prove someone killed them: protective or investigative roles may also visit.

Avoid revealing information just to demonstrate that you are helpful. A public result or role claim can also tell enemies whom to attack. Think about why you are claiming and ask the GM about rules, without expecting the GM to tell you the best strategy.

## Playing Mafia or another hostile team

Being assigned Mafia does not mean you did anything wrong. It means you are playing one of the game’s intended sides. Your goal is to help your team meet the win condition in your role message while surviving Town’s scrutiny.

Read the teammate information and use your authorized faction channel. Discuss targets, claims and how you will respond to questions. Do not assume every player in a themed story belongs to the faction you expect from the original fiction.

You still participate in daytime discussion and voting. Give understandable reasons, stay engaged and remember that your teammates may disagree publicly as part of the game. Lying about your role or suspicions is often legal; inventing a fake message from the GM or using prohibited outside channels is not.

If your faction has a shared kill, coordinate who will carry it. **The carrier uses their one nightly action choice.** For example, a teammate with a roleblock cannot both carry the faction kill and roleblock on the same night. Another teammate may carry the kill while that player blocks.

The carrier uses `/factionkill target:...`. The team does not gain an extra shared kill for every member who enters a command. Check the confirmation and coordinate with teammates. Use only the faction access the GM grants; a dead teammate needs explicit assistant permission to continue helping.

The usual Mafia win involves controlling at least half the living players with other killers removed, but read your game’s actual condition. Another hostile team or independent killer may also threaten you.

## Playing Third Party, independent or neutral

Third Party is a category, not a single shared team or goal. Do not assume every independent character is your ally or that you know who they are.

Your role message is essential. A Serial Killer might need to be the sole survivor, reach a personal kill total while alive, or use another explicitly configured rule. A Survivor, Jester or custom role can have a different goal that the GM adjudicates manually. Do not substitute a rule you remember from another game.

If you kill independently, submit the personal action named in your role message with `/action`; do not assume `/factionkill` is your command. Successful personal kills and attempted kills are different. A kill blocked or stopped by protection does not count toward a successful-kill goal.

You can discuss, vote, claim and bluff like other living players. Decide what information you can reveal without destroying your own objective, and ask the GM privately if your win condition is unclear. Do not secretly organize with another player unless your rules or private channels permit it.

## Voting and discussion without feeling lost

Use `/vote target:@Player` to vote for the real participant you suspect. `/unvote` removes your vote. Voting for someone else changes your existing vote; you are not adding a second ordinary vote.

Use `/votecount` before casting what might be a final vote. The bot’s displayed threshold matters because some roles change vote weights or how many votes a player needs to be eliminated. A majority-ending vote can close the day immediately, so read what has been said before making it.

If enabled, you can type `VOTE: name` and `UNVOTE` in the public game channel. Look for the bot’s acknowledgement rather than assuming an unclear name counted. Slash commands are a good choice when names are similar.

**No Lynch** means ending the day without a voting elimination, if the game allows it. It is different from not casting a vote. Ask about the rule if you cannot find the option.

A **read** is your current opinion about someone’s alignment. A **claim** is what a player says their character or role is. A **counterclaim** is an overlapping or competing claim. None is automatically proof. `/claim`, `/unclaim` and `/claims` help record statements, but the bot does not certify them against the hidden setup.

It is fine to say, “I’m new and I don’t understand that argument.” Useful questions are better than pretending certainty. Explain what you think, be willing to update it and separate game suspicion from personal dislike.

## Using night actions correctly

1. Read `/abilities` and your role message before choosing.
2. Run `/action`, select your named action if you have a menu, and select the required target or targets.
3. Read the private confirmation. You can replace your selection before actions close; a new choice replaces the old one.
4. Use `/unaction` to cancel a personal choice when allowed. Do not assume changing your mind after the deadline is permitted; contact the GM.

You may have several available actions but can choose **only one per night**, including carrying a shared faction kill. A two-target action is one action aimed at two people, not permission to select two separate abilities. Some actions need no target.

**One-use**, **1x** or **one-shot** means a limited ability, not a role you lose after one night. Normally you remain a living player after using it and can still discuss and vote. Use `/abilities` to check the remaining count. An unused limited action does not have to be spent immediately.

For this bot’s limited personal actions, the use is spent when the GM applies the night even if the attempt is blocked or fails. Previewing, changing or cancelling an unapplied choice does not itself spend the use. Role-specific restrictions can also limit which nights or targets are legal.

Do not infer an entire setup from a failed action. Protection, blocks, redirection and other mechanics may be involved. Read the result you actually received, and ask the GM to clarify wording if necessary.

## Death, automatic resurrection and replacements

After you die, stop living-game discussion, voting and actions. Whether your role and faction are revealed depends on the game and your character’s reveal policy. Do not reveal additional private information merely because you are dead.

Use dead chat only when you have access, and follow the GM’s rules. You cannot continue coaching living players through private messages just because you know them. A GM may explicitly assign a dead player to assist a particular player or faction; that is specific permission, not general authority to share secrets or use game controls.

Some characters have **automatic resurrection**. If your role has it, the first eligible normal death schedules a return at the next dawn, once per game. You are still dead while waiting: no voting, actions, assistance or dead-chat access. Wait for the bot’s return announcement before rejoining play. Remaining action uses do not reset, and GM kills/modkills bypass this automatic return. A public reveal cannot be made secret again after you return.

If you need to leave while alive, use `/quit` or the signup post’s Leave button. This asks for a replacement; it does not immediately remove your role from the game. Tell the GM about your availability and follow their instructions until the replacement is arranged.

An incoming substitute takes over the slot’s existing role and state. Their role may already have spent uses or have a queued action: check with the GM before submitting. The outgoing player’s private notebook does not transfer automatically.

A dead player cannot simply click Join and become alive again. Joining after play begins adds them to the sub list. The GM must approve any re-entry and consider information they have seen. Former Mafia cannot return into a Town slot; other permitted combinations still need the GM’s approval.

## Private notes and fair play

`/notes edit` opens your private notebook. Keep up to **4,000 characters per game**: suspicions, vote history, questions and action results. `/notes view` displays it privately; `/notes clear` empties it. GMs and assistants cannot inspect someone else’s notebook through these commands.

Take notes on what people say rather than searching for personal information about players. Keep game discussion in approved places. Do not use outside accounts, private alliances or information obtained after death to influence living players. Follow your GM’s policies on AI tools, screenshots, quoting PMs and outside assistance; the existence of an AI theme generator does not grant players permission to use AI during play.

If someone becomes personal, harasses you or makes you uncomfortable, contact the GM. You can make a sharp argument about a vote without insulting the person casting it.

## Your first day: a small example

You receive a fictional character with the **Vanilla Townie** role. You have no night action. On Day 1, Alex votes for Morgan because Morgan changed an explanation. Sam agrees but gives no reason. You ask Sam what persuaded them and tell the group what you think of Morgan’s answer.

You vote using `/vote`, check `/votecount` and reconsider if new information changes your view. If the majority is reached, you stop posting. At night, you wait; a Vanilla Townie does not need to invent an action. On Day 2, you compare the new information with yesterday’s arguments.

If you had been Mafia, the same conversation would be an opportunity to participate plausibly while advancing your team’s goal. If you had been independent, you would consider how the vote affected your own stated objective. Each side is a legitimate part of the game.

## Quick command card

Use **`/help`** for the general command guide. Its topic menu separates player commands, night actions and host controls. The optional `command` field looks up one command's actual required and optional fields. Help is private, needs no game and does not reveal secret roles. Use `/learn` instead when you want lessons and practice questions.

| You want to… | Use |
| --- | --- |
| Learn with private practice questions | `/learn` — optionally choose a topic |
| Retrieve your role | `/role` |
| Check your action menu and uses | `/abilities` |
| Vote or remove a vote | `/vote` · `/unvote` |
| Check today’s count or an earlier day | `/votecount` · `/votecount day:1 history:True` |
| Read voting statistics | `/votestats` — hidden alignments stay hidden mid-game |
| Record, withdraw or read public claims | `/claim` · `/unclaim` · `/claims` |
| Choose or cancel your personal action | `/action` · `/unaction` |
| Carry your faction’s shared kill | `/factionkill` — only if your role/faction permits it |
| Read phase, living players and deadline | `/game status` |
| Edit, read or clear your own notes | `/notes edit` · `/notes view` · `/notes clear` |
| Request a replacement | `/quit` or Leave on the signup post |
| Volunteer or stop volunteering as a sub | `/sub join` · `/sub leave` |
| Read the substitute list | `/sub list` |

When in doubt, ask the GM privately. You are not expected to know hidden mechanics or solve the game perfectly. Participate honestly as a person, deceive only within the rules of your assigned side, and let everyone else enjoy discovering the mystery too.
