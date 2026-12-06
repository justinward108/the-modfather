# GM’s Guide to The Modfather

A practical handbook for experienced Mafia hosts using Discord. You do not need programming or server-administration experience to use this guide. It assumes The Modfather and its theme dashboard are already available on your server.

**The bot handles bookkeeping; you remain the GM.** It manages signups, secret role delivery, votes, deadlines, common night actions and game channels. You review night results, rule on unsupported mechanics, handle exceptional situations and decide when a custom win has occurred.

**For sharing:** pin the link to this guide in your GM channel. The Star Wars Mafia example contains setup spoilers. Do not post that section in an active game using that setup.

## Contents

1. [Your first game: the short version](#your-first-game-the-short-version)
2. [Access and where everything happens](#access-and-where-everything-happens)
3. [Build and manage a theme](#build-and-manage-a-theme)
4. [Generate or revise a theme with AI](#generate-or-revise-a-theme-with-ai)
5. [Role PMs and announcements](#role-pms-and-announcements)
6. [Custom roles and night mechanics](#custom-roles-and-night-mechanics)
7. [Rules, deadlines and win conditions](#rules-deadlines-and-win-conditions)
8. [Run signups and start the game](#run-signups-and-start-the-game)
9. [Run days and nights](#run-days-and-nights)
10. [Interventions, replacements and assistants](#interventions-replacements-and-assistants)
11. [Finish and clean up](#finish-and-clean-up)
12. [Star Wars Mafia: a complete hosting walkthrough](#star-wars-mafia-a-complete-hosting-walkthrough)
13. [Discord command reference](#discord-command-reference)
14. [Troubleshooting and FAQ](#troubleshooting-and-faq)
15. [A short message to pin for players](#a-short-message-to-pin-for-players)

## Your first game: the short version

1. Run `/mafia dashboard`, sign in with Discord and choose your server.
2. Open or create a theme. Check the characters, roles, factions, PMs, rules and supported player counts.
3. At the top, under **Manage this theme**, choose **Who can see this design?** Select **Private — only me** or **Shared — this server’s game runners**, then **Save theme** or **Save changes**.
4. In the intended public game channel, run `/game new`, choose the saved theme from the dropdown and enter the player count.
5. Players use the public signup post’s **Join** button. Confirm the roster of Discord participants and your advertised rules before starting.
6. Run `/game start`. Check the private host channel for assignments and delivery warnings. Players can retrieve their own PM with `/role`.
7. Let the day run. Majority or the deadline ends voting and locks the channel. Night starts automatically if enabled.
8. During night, use `/host actions`, then `/host closeactions` when appropriate, then `/host resolve`.
9. Review the preview and handle anything needing your ruling. Press **Apply & start the day** once ready. Repeat until the game ends.
10. Declare any manual win with `/host end`. Preserve anything you want from the private channels before `/game cleanup`.

In examples, `@Player` means choose the actual member or target from Discord’s suggestions. A character such as Luke Skywalker is a secret role assignment; players normally vote for Discord participants, not hidden character names. Use Discord’s command fields rather than typing square brackets literally.

For new players, recommend **`/learn`** before the game or whenever they have time. This private interactive guide offers ten short lessons, topic navigation and practice questions with immediate feedback. It does not inspect secret assignments or mutate the game, requires no AI service, and does not report grades to the GM. It teaches general mechanics rather than coaching anyone through your actual setup. The signup post, opening and role cards remind players about it. Your posted rules and individual PMs still take priority.

## Access and where everything happens

Run `/mafia dashboard` to obtain the dashboard link. A configured game-runner role, the bot’s admin role, or Manage Server permission allows dashboard access and game creation. If you cannot access your server, ask its owner to grant the appropriate access. You do not need to install or configure the bot yourself.

The **theme dashboard** is where you design and save setups. **Discord** is where you open signups and run games. Saving a theme does not start a game.

| Place | Purpose and audience |
| --- | --- |
| Original game channel | Public signups, discussion, votes, phase announcements and deaths. |
| Private host channel | Secret assignments, host reports and operational warnings. |
| Individual player–GM room | That player’s role information, personal action records, results and conversations with the GM; explicitly assigned assistants can join. |
| Non-Town faction channels | A private channel for every non-Town faction. No Town team channel is created. |
| Dead chat | Private discussion for dead players. |
| Bot DM or private command response | Individual role retrieval, action confirmations and other personal information. |

Game channels are created when you run `/game start`, not when you merely save a theme or open signups. The bot also manages Alive and Dead roles. Channel names can vary with the game and faction names.

Extra people cannot be added to a bot DM. Use player–GM rooms and the assistant command for shared support.

The public opening never lists the hidden role roster. `/game roster` is not a player command. You receive the assignments privately. Claims do not verify that a claimed role or character exists in the setup.

## Build and manage a theme

Choose **New theme**, give it a name and write a short description suitable for the public signup post. Keep secret role counts, factions and twists out of that description.

### Characters, roles and factions

Each character row represents one player slot:

| Field | What you are deciding |
| --- | --- |
| Character | The fictional identity assigned to the player. Names must be unique within the theme. |
| Role | The actual mechanical role: Cop, Doctor, Roleblocker, a custom role, and so on. |
| Shown as | An optional flavor name for the role. Renaming Doctor to Rebel Medic does not change its mechanics. |
| Faction | The team or alignment for this slot. Check the faction’s mechanical kind as well as its name. |
| Modifiers | Mechanical changes such as Bulletproof, Hated or a shot limit. Confirm the bot supports the effect you intend. |
| Votes | A vote-weight override. Blank uses the role’s default; ordinary players normally have one vote. |
| Only with N+ players | A slot that becomes eligible at a particular game size. Blank means it is always included. |
| Role PM | The private text sent to the assigned player. |

Use the role picker to search the catalog. A role’s name alone does not guarantee that its particular version is automated. Check its action and whether it is marked for the host to rule on.

For factions, **kind** determines the bot’s win logic: Town, Mafia or Third Party. A faction called “Empire” with Mafia kind uses Mafia win logic. Its name is flavor, not an independent win rule. You can also configure its investigation result and shared night kill. A shared faction kill is separate from members’ personal role abilities.

### Supporting different player counts

The supported-count indicator tells you what the saved design can actually seat. Nine always-included slots make a nine-player theme. To offer eight and nine, build eight base slots and make the ninth eligible at nine players; review balance at both sizes.

Optional slots are not a balance tool by themselves. Check which roles and faction proportions exist at every advertised count. `/game new` accepts only a count the theme supports. AI-generated themes initially target the exact requested count; edit the optional-slot settings if you want alternatives.

### Save, privacy, copies and deletion

The **Manage this theme** panel is at the top of an open theme. Its **Who can see this design?** selector has two choices:

- **Private — only me:** other game runners cannot browse, open, edit, delete or start this saved design through the bot or dashboard.
- **Shared — this server’s game runners:** other authorized runners can work with the design. This does not reveal the setup to ordinary players.

Changing the selector is an edit: click **Save theme** or **Save changes** afterward. AI-generated drafts begin private and unsaved. Only a saved design’s creator can change its visibility. For an older unowned theme or someone else’s shared design, choose **Make my own copy**, then choose visibility and save your copy.

**Delete theme** removes the saved design after confirmation. **Discard draft** closes an unsaved theme. Deleting a design is different from cancelling a game or cleaning up its channels.

A game uses the theme snapshot taken when it was created. Editing, revising, making private or deleting the saved design does not rewrite an existing game. Finish setup corrections before opening signups where possible. Changing privacy also cannot retract information already disclosed to people.

## Generate or revise a theme with AI

### Create a starting draft

Choose **Generate with AI**, enter 5–30 players and describe the setting, complexity and mechanics you want. For example:

> A nine-player space-opera mystery with six Town, two Mafia and an independent killer. Use recognizable characters, investigative and protective roles, 72-hour days and 24-hour nights. Keep the public signup description spoiler-free.

Optional controls let you narrow the draft:

- **Factions:** leave everything unchecked for AI choice, or select Town and at least one opposing faction. Available selections are Town, Mafia and Third Party. An explicit selection must appear in the draft and excludes unselected factions. Third Party generation currently uses independent killers with automated wins.
- **Must-have roles:** add one row per required player slot. Select a supported catalog role and optionally its faction. Add the same role again for two copies. AI fills the remaining seats. Required roles cannot outnumber players or contradict your selected factions.

The resulting draft is editable. Review the private GM notes, every role PM, action limits and win condition. The generator checks structure and supported mechanics; it does not establish that a setup is balanced or that all prose is consistent. Generated setups require Town to outnumber all opposition combined.

Use **Minimum Vanilla Townies** and **Minimum one-use roles** if you want guaranteed minimum counts. Blank lets AI choose. These reserve distinct player slots: a Vanilla Townie has no action, while a one-use role has one action with one attempt across the game. The generator rejects a draft that omits the requested minima. Check that your required roles and faction choices leave enough seats for the requested mix.

### Change a draft with another AI request

Open the theme and use **Update with AI**. Describe a specific change:

> Keep all nine characters and their factions. Give Han Solo a one-use kill instead of an unlimited kill, update his role PM, and leave the other roles unchanged.

AI edits the current design, including unsaved edits. Review the revised draft, then save explicitly. **Undo AI update** restores the version before the latest AI revision and discards any subsequent edits to that version. AI does not change the theme’s identity, owner or Private/Shared selection.

Generation sends your description and preferences to the AI provider. Revision additionally sends the current design, including secret role details. Neither operation posts the design to Discord. These requests use the server’s AI account and can incur a charge. If AI is unavailable, ask the bot administrator; ordinary manual theme editing still works. Allow a minute between requests. There is no need for a GM to manage an API key.

## Role PMs and announcements

### Write and check role PMs

Open a character’s **Role PM**. **Insert starter PM** fills a draft for that row; **Starter PMs for empty slots** fills empty rows together. Read the preview and replace GM drafting notes with final text.

Supported role-PM placeholders are `{character}`, `{role}`, `{faction}` and `{player}`. For example:

```text
You are **{character}**, aligned with **{faction}**.

You are the **{role}**. Each night, choose one player to investigate.
You learn their investigation alignment, which may differ from their true faction.

You win when every threat to the Town has been eliminated.
```

Use that investigation wording only for an appropriate alignment-investigation role. Write the actual mechanics and win condition for every other role.

Lines containing `[GM: …]` are drafting notes and are omitted from player delivery. The bot warns about unfinished PMs, but a warning is not proof that the remaining text is complete. Review before starting. Roles marked **check text** need particular care: starter wording is a draft, not an authoritative rule for every Mafia community.

The bot adds relevant command instructions, faction-kill information, teammates and vote weight to the role card. A player can use `/role` again privately. Blank PMs receive a basic role card; they do not prevent starting the game.

### Prepare day and night flavor

The dashboard’s announcement workshop stores reusable day and night opening text. Its preview is private to the editor and does not post to Discord.

| Placeholder | Filled at the phase transition |
| --- | --- |
| `{theme}` | Theme name |
| `{day}` | Day/night counter |
| `{alive}` | Living-player count |
| `{majority}` | Current majority threshold |
| `{deadline}` | Phase deadline text |

Use `{{` and `}}` for literal braces. Do not use role-PM placeholders in announcements. Automatic voting instructions, death reports and deadline information are retained alongside your flavor.

For a one-time announcement in a running game, use `/host announcement phase:day text:...` or choose `night`. This saves a private preview for the **next** matching transition; it does not publish immediately. A blank text suppresses flavor for that transition. After that one use, the regular theme template applies again. Do not put secret information in public flavor.

The bot pins the signup post, opening, phase announcements, death and lynch notices, other public game announcements and each finished day’s final voting result. Individual vote messages and live count queries are not automatically pinned. A failed pin leaves the message posted and generates a private host warning.

## Custom roles and night mechanics

Create a custom role when a catalog entry does not match your intended version. Set a clear role name and description, then choose supported action mechanics or **Host resolves by hand** for an effect the bot cannot resolve.

Automated actions include kills, strong kills, protection, bodyguard, roleblock, jail, alignment and role investigations, tracking, watching, bus driving, redirection and commuting. A jail combines block and protection. Bus drive and redirect need two targets; a commute needs no target.

An action menu can contain several named actions, each with its own use pool. For example, a character might have unlimited Jail, a one-use investigation and a two-use protection. **The player chooses only one action per night.** These are alternatives, not permission to use all three together.

- Blank use limit means unlimited. Enter 1 for a one-off action, 2 for two uses, and so on.
- Players view choices and remaining uses with `/abilities` and select an action through `/action`’s `action` field.
- A new selection replaces the old queued personal choice. Previewing or cancelling does not spend a use.
- Applying the night spends a limited personal-action use even if the action was blocked or unsuccessful.
- Carrying the faction kill also occupies that player’s nightly choice. A Mafia Roleblocker cannot both block and carry the kill that night.
- Character-specific action menus override the custom role’s inherited menu. An empty menu falls back to the role’s normal action.

The resolver’s order is commute; jail/roleblock; bus drive; redirect; protection; kills; investigations. Jail/roleblock effects are processed together: a blocked roleblocker’s block still lands. Relevant supported modifiers and passives can alter results, so review the preview rather than calculating from prose alone.

Manual effects appear under **Needs your ruling**. The bot records the request; it does not automatically invent a resolution. Decide the effect, communicate any private result yourself and make supported state changes with host commands. If a mechanic cannot be represented by the bot’s controls, track it yourself and explain the procedure to the affected players before play.

### Automatic resurrection

In a character’s expanded mechanics controls, enable **Automatically resurrect at the next dawn, once per game**, then save before creating the game. A normal lynch or night death consumes that character slot’s one return and schedules it for the next dawn. A night death returns during that same dawn transition; a daytime death waits through the following night. Applying the night processes returns before checking wins. Previewing does not consume the return.

While waiting, the player is dead: they cannot vote, act, be assigned as an assistant, take a replacement slot or enter dead chat. Their normal death reveal still occurs and cannot be retracted. At dawn, the bot announces the return and restores living/faction permissions. Uses and other role state do not reset, and replacement occupants inherit whether the slot has already spent its return. Pending returns delay automatic win checks; the GM can still deliberately end a game manually.

Immediate GM kills, queued GM dawn kills and modkills bypass automatic resurrection. A deliberate `/host revive` can bring a pending player back early, clearing the pending return without restoring the spent resurrection. This is a passive character mechanic, not an extra night action. Its rules are included in the player’s role card.

## Rules, deadlines and win conditions

Set the starting phase, death-reveal policy, No Lynch permission, deadline tie rule, text voting, automatic night transition and automatic ending in the theme before creating the game.

### Voting and death reveals

Majority ends the day immediately. Hated/Loved effects and vote weights can alter thresholds; use the bot’s announced counts. At a day deadline, the bot uses plurality. A tied deadline vote follows the theme’s tie rule, such as No Lynch or a random resolution.

The default death reveal can show character/role/faction, character/faction, or character only. An individual character can have its own override even when other characters reveal normally. In a running game, `/host reveal` changes a living player’s reveal policy; choose the appropriate dropdown option. It cannot retract a reveal already published.

The starting roster remains secret regardless of death-reveal settings. Older screenshots may show an **Open setup** checkbox. The current bot does not publish the starting roles, including for legacy themes that had that option enabled.

### Deadlines

Theme day and night lengths are defaults. Zero means no automatic deadline for that phase. You can also align deadlines to a particular clock time and choose reminder intervals. Clock-time input uses the server’s configured timezone; displayed Discord timestamps adapt to each viewer.

| Situation | Example |
| --- | --- |
| Give this phase 48 hours from now | `/host deadline when:48h` |
| Set an explicit date/time | `/host deadline when:2026-12-12 20:00` |
| Move the current deadline back two hours | `/host extend by:2h` |
| Remove the deadline | `/host deadline when:none` |
| Reopen night actions for an hour | `/host reopen until:1h` |

**Day deadline:** voting ends, plurality is resolved, the channel locks and night begins if automatic night is enabled. **Night deadline:** actions close and the GM receives a preview. It does not automatically publish dawn results. The GM must apply the night.

### Wins

- **Town:** no Mafia-kind players and no killing third parties remain.
- **Mafia-kind faction:** at least half the living players, with no other killers remaining.
- **Killing third party:** use the configured win mode. The legacy mode can allow an alone/one-on-one ending; **sole survivor** requires being the only living player. **Kill goal** requires the specified successful personal-kill total while still alive.
- **Other special wins:** the GM declares them with `/host end`, naming the winner or winners.

A personal kill goal does not count protected or blocked attempts, faction kills or host kills. Automatic ending can be disabled for a theme if you need to adjudicate unusual endings. Write the chosen condition in the player’s PM.

## Run signups and start the game

### Open signups

In the intended game channel, run `/game new theme:Star Wars Mafia players:9`, selecting the saved theme in Discord’s dropdown. The command’s private response links to the public signup post. A private unfinished-PM warning is separate from that post.

The signup post stays in place throughout the game:

| Button | During signups | After the game starts |
| --- | --- | --- |
| Join | Takes an open seat; when full, adds the person to the sub list. | Adds the person to the sub list. |
| Leave | Removes the user’s signup or sub entry. | Removes a sub entry, or requests a living player’s replacement. The slot remains occupied until the GM replaces them. |
| Sub list | Volunteers as a substitute. | Volunteers as a substitute. |

The same buttons are visible to everyone, so membership is checked privately when clicked. Someone cannot use Leave to remove another person. Ended games disable the buttons.

Use `/game add member:@Player` or `/game remove member:@Player` to manage signups, and `/game players count:9` to change the intended size before starting. A size change must still fit the theme and existing signup count.

If the original post or its buttons really are missing, `/game signups` repairs the post or replaces a deleted one without discarding joined players. It is a recovery tool, not a required step after every start. There can be one active game per game channel; use separate channels for simultaneous games.

### Before pressing start

- Check the actual signup count and advertised size.
- Finish PMs and read any warnings.
- Confirm deadlines, ties, reveal rules, action limits and special wins.
- Explain claims, substitutions and assistant eligibility to players.
- Keep GM-only material out of the public signup description and announcements.

Run `/game start` when ready. The bot assigns roles, creates the private game rooms and delivers PMs. Check the host channel for setup or delivery problems. If a player’s DM is unavailable, they can use `/role`; do not solve delivery by posting their role publicly.

## Run days and nights

### Day

Players use `/vote target:@Player` and `/unvote`. If text votes are enabled, `VOTE: name` and `UNVOTE` also work in the main game channel. Use the actual participant’s recognizable name and check the bot’s acknowledgement.

`/votecount` shows the live count. `/votecount day:1 history:True` shows an earlier day and its ordered vote history. `/votestats` summarizes voting on Mafia, not Mafia, No Lynch and unknown targets. Mid-game public statistics use revealed information; hidden alignments remain unknown. Host-only complete statistics are private. After the game, the complete breakdown is available.

`/claim`, `/unclaim` and `/claims` record public claims. Duplicate claims and claims involving publicly dead characters can be highlighted, but this does not confirm a secret pairing or the existence of a role. Fake claims remain a normal part of Mafia.

At majority, the bot closes voting and applies the channel lock before publishing the result. Dead and former players stay muted; the GM and bot retain speaking access. Discord Administrator accounts and the server owner bypass channel restrictions. A player using such an account cannot be reliably silenced by the bot; ask the server owner to arrange ordinary playing permissions.

To call time early, use `/host endday`; this resolves the current plurality. Use `no_lynch:True` only if you intend to force No Lynch. `/host night` can also end an active day by plurality before starting night. Neither is a harmless pause button. Use `/host lock` for a manual discussion lock.

### Night: collect, close, preview, apply

1. Players submit personal actions through `/action`. Faction-kill carriers use `/factionkill`. Confirmations and role details stay private.
2. Check `/host actions` for submissions and missing actions. No-action roles do not need invented submissions.
3. Let the deadline close actions, or use `/host closeactions` when you intend to close early. Use `/host reopen` if a legitimate correction or late submission should be allowed.
4. Run `/host resolve`. Read the deaths, private results and **Needs your ruling** section. Previewing does not apply deaths or spend shots.
5. Resolve manual effects and communicate their private results. If necessary, queue an adjudicated death for dawn using `/host kill player:@Player at_dawn:True`. That command is an unconditional host kill, not a normal attack subject to protection.
6. Preview again after changes. When satisfied, press **Apply & start the day**. Alternatively, `/host day` applies the night and begins the next day; its optional `ends` field sets that day’s deadline.

Do not use Apply as another preview. Applying is the point where the game advances, limited actions are spent and results are delivered. Recheck after a late action or GM intervention rather than relying on an older preview.

## Interventions, replacements and assistants

### Correcting or adjudicating the game

#### Change a character during play

Use `/host edit player:@Player role:Jailkeeper` to change an assigned role during any active day, dusk or night. Choose the role from the dropdown; saved custom roles in this game's snapshot are included. Optional `character` and `pm_text` fields change the character name and private role message. This also works on dead characters, but does not revive them or rewrite their already-published death reveal. Finished games cannot be edited this way.

To change the action menu directly:

- `/host addaction player:@Player name:Emergency protection ability:Protect a player from kills uses:1` adds a one-use choice alongside existing actions. Choose the ability in Discord's dropdown; omit `uses` for unlimited.
- `/host editaction player:@Player action:... uses:3` sets that action's **total** allowance to three, including uses already spent. Use `unlimited:True` to remove the limit. Optional `name` and `ability` change those fields.
- `/host removeaction player:@Player action:...` removes the selected choice. Removing the last action leaves no personal night action; it does not restore the old role default.

The action dropdown includes exhausted actions so you can correct them. Spent uses remain spent unless you explicitly set `reset_uses:True`. On `/host edit`, that resets the character's action-use counters; on `/host editaction`, it resets only the selected action's counter. A replacement inherits the edited slot and remaining uses. Players still choose only one action per night, including carrying a shared kill.

Changing a role replaces its action menu with the new role's normal abilities. Slot modifiers and vote overrides remain, so review those when changing roles. Role/action changes clear old custom PM text to avoid contradictory instructions; the bot provides a current basic role card, and you can set replacement prose with `/host edit pm_text:...` afterward.

Edits cancel that player's queued personal action and any faction kill they were carrying, while leaving other players' submissions intact. The player and GM receive private notices. If actions have closed, use `/host reopen` before accepting a revised submission. Preview again before applying. Editing does not change faction, revive the character, reopen voting, advance phases or automatically end the game; adjudicate any resulting threshold/win changes deliberately.

These commands change only the running game's snapshot, not the saved dashboard theme. Use the dashboard for future-game changes.

| Need | Tool and consequence |
| --- | --- |
| Pause public discussion | `/host lock`; `/host unlock` restores discussion as appropriate for the phase. |
| Force a lynch | `/host lynch player:@Player`; treat this as an actual forced result, not an edit to a vote. |
| Kill immediately | `/host kill player:@Player cause:...`; cause text is public. |
| Include a GM-adjudicated death at dawn | `/host kill player:@Player at_dawn:True`; cannot be blocked or protected. |
| Remove a player for inactivity/rule-breaking | `/host modkill player:@Player reason:...`; this is a death, not a substitution. |
| Restore a dead player | `/host revive player:@Player`; review information they learned while dead first. |
| Set special winners | `/host end winners:Town` or a comma-separated list of winner labels. |
| Hand off hosting | `/host transfer new_host:@NewGM`; a living player cannot become host. |

If automatic night is disabled, unlocking a day ended by mistake can reopen voting. This is not a general rollback of deaths, information already delivered or an applied night. A revival likewise cannot make players forget a public flip or dead-chat information.

### Substitutes and returning players

Players volunteer with the signup buttons or `/sub join`. `/quit` requests a replacement; it does not immediately kill or erase the slot. The GM chooses the replacement with `/host replace player:@Outgoing new:@Incoming`.

The incoming player inherits the **slot**: role, current state, votes, claim and queued action, including remaining action uses. Check `/host actions` and the new player’s understanding before closing a night. Voting records remain associated with the slot and show previous occupants.

Dead players may join the sub list. Returning to a living replacement slot needs GM approval:

- A former Town player can return as Town or Mafia.
- Anyone who has played Mafia in this game cannot return as Town, even across multiple lives/replacements.
- Other faction combinations are your ruling. Consider all private information they have seen, not just their original alignment.

Re-entry is not the same as `/host revive`: replacement takes over another living slot; revival restores the dead slot. Returning players lose dead-channel access appropriate to their new living status, and their old private player room becomes read-only. Remove assistant grants before returning an assigned assistant to play.

### Running a game with co-hosts

Use `/game cohost member:@CoGM` to give another non-player full hosting access. You can add co-hosts during signups or during play. Every current host can use all game-host controls: start/cancel/cleanup, phase changes and night application, deadlines, role/action edits, replacements, assistant assignments, host transfer and ending the game. Co-hosts can add or remove other co-hosts. These are trusted GMs, not limited assistants.

Co-hosts can read and speak in the private host room, every player–GM room, faction channels and dead chat, and can speak while the main game channel is locked. Host notices and night previews are available to them. Assignments survive restarts and apply to this game only. They do not grant server-administrator permissions or ownership of the creator's private saved theme.

Use `/game cohost member:@CoGM remove:True` to remove a co-host's game access. The primary host remains until `/host transfer` is used; transferring to an existing co-host preserves the other co-hosts and removes the outgoing primary host's hosting access. Current/former hosts cannot then enter a player or substitute slot in the same game. Players cannot become co-hosts, and assistant assignments must be removed before promoting an outside helper. Removing a co-host cannot erase information already seen or override Discord Administrator permissions.

### Scoped assistants (limited access)

Only the game’s GM assigns assistants. Assign access deliberately under the rules you announced:

| Assignment | Example | Access |
| --- | --- | --- |
| Player support | `/host assistant member:@Helper scope:player player:@Player` | That player’s private GM room and role information. |
| Faction support | `/host assistant member:@DeadMafia scope:faction faction:Mafia` | The selected faction’s channel. A dead Mafia player can help surviving teammates this way. |
| GM overview | `/host assistant member:@CoGM scope:gm` | Whole-game overview and game rooms; outside non-players only. |
| Remove assignments | `/host assistant member:@Helper remove:True` | Removes that member’s assistant grants and restores ordinary access. |

Living players cannot be assistants. Dead players cannot receive whole-setup GM scope. Helpers can have multiple explicit player/faction assignments, but assistance does not grant voting, night-action or GM-control authority. Player-support access follows the supported slot through a substitution. Town has no faction channel; assign Town support to individual players if your rules allow it.

## Finish and clean up

The bot ends on supported automatic win conditions when automatic ending is enabled. For manual outcomes, use `/host end winners:...`. The ending reveals the final assignments; final voting records remain available. `/game cancel` cancels the game rather than declaring a normal winner.

Before `/game cleanup`, copy any role-room conversations, reports or other channel content you want to retain. Cleanup deletes channels and roles made for that game. It leaves the original main game channel and signup post in place. It is not a command for temporarily hiding a channel.

Player notebooks are separate from room conversations. `/notes edit`, `/notes view` and `/notes clear` operate on the caller’s own notebook, capped at 4,000 characters per player per game. GMs and assistants cannot retrieve another player’s notes through the bot. Replacements do not inherit the outgoing person’s notes. A returning account keeps its own notebook; notes can also be retrieved for an older participated game using `game_id`.

## Star Wars Mafia: a complete hosting walkthrough

**GM-only setup spoilers.** The following assignments and visible settings are transcribed from the supplied **Star Wars Mafia** design screenshot. The sample votes, actions and ending below are a teaching scenario, not a record of a game that occurred. The screenshot does not show the newer individual action-menu or Serial Killer win-mode controls, so check those in the saved theme before hosting.

### The shown design

Description: **Fight for control of the galaxy!** All nine slots are always included, with no displayed added modifiers or vote-weight overrides.

| Character | Role | Faction |
| --- | --- | --- |
| Luke Skywalker | Cop | Town |
| Princess Leia | Doctor | Town |
| Han Solo | Vigilante | Town |
| Obi-Wan Kenobi | Watcher | Town |
| Chewbacca | Bodyguard | Town |
| R2-D2 | Tracker | Town |
| Emperor Palpatine | Godfather | Mafia |
| Darth Vader | Roleblocker | Mafia |
| Boba Fett | Serial Killer | Third Party |

The screenshot shows 72-hour days, 24-hour nights, reminders 24 hours and 1 hour before a deadline, automatic night transitions, a Day 1 start, full character/role/faction death reveals, No Lynch on deadline ties, No Lynch voting allowed, text voting enabled and automatic ending enabled. Roleblock notifications are off. Mafia has a shared kill. Town’s usual investigation result is innocent; Mafia and Third Party normally read guilty, while Godfather mechanics can alter Palpatine’s result.

The screenshot’s old Open setup checkbox does not apply to the current bot: do not list this table in the public opening. This is also a powerful, potentially lethal setup. Six Town roles all have abilities, with a Vigilante, Mafia kill and Serial Killer kill in play. Review balance, shot limits and the killer’s win mode rather than assuming the pictured design is a recommended balanced setup.

### Prepare and open

1. Open **Star Wars Mafia** from the dashboard. Confirm the table above against your current saved version.
2. Fill the PMs; the screenshot shows empty PM editors. Explain the investigative results, protection/bodyguard differences, Han’s kill limit if any, and Boba’s exact win condition.
3. Choose Private or Shared and save. Make any action-limit or win-mode changes before creating the game.
4. Run `/game new theme:Star Wars Mafia players:9` in the public game channel. Choose the theme suggestion rather than entering an unrelated name.
5. When nine actual participants have joined, run `/game start`. Record which Discord account received each character from the private host assignment list. All commands below target those accounts, not a published character roster.

### Day 1

With nine ordinary one-vote living players and no special threshold modifiers, a majority is five. Players discuss and vote. Suppose one participant reaches five votes: the bot locks the channel, records the final count, announces that player’s configured flip and starts night. A deadline with no majority instead uses plurality and the configured tie rule.

For this demonstration, suppose the lynched player held Han Solo. Do not also submit a Vigilante action for that dead character that night.

### Night 1

Here is one coherent submission example among the surviving roles:

| Player holding | Example choice |
| --- | --- |
| Luke Skywalker | `/action` targeting the participant holding Palpatine. |
| Princess Leia | `/action` protecting the participant holding Luke. |
| Obi-Wan Kenobi | `/action` watching the participant holding Leia. |
| Chewbacca | `/action` guarding the participant holding Obi-Wan. |
| R2-D2 | `/action` tracking the participant holding Vader. |
| Emperor Palpatine | Carries the Mafia `/factionkill` against the participant holding Leia. |
| Darth Vader | `/action` roleblocking the participant holding Luke. |
| Boba Fett | `/action` killing the participant holding R2-D2. |

Palpatine carrying the kill leaves Vader free to block; having Vader do both would violate the one-action-per-night rule. Palpatine’s lack of a personal action does not prevent carrying the shared kill.

Close actions and run `/host resolve`. In this example, Luke is blocked, so do not manually send an alignment result merely because you know Palpatine’s role. With block notifications off, the absence of a useful result is not a promise that the player receives an explicit “you were blocked” message. The Mafia attack on Leia is not stopped by Leia protecting Luke. Chewbacca is guarding Obi-Wan rather than either kill target. R2-D2 is attacked by Boba. Let the actual preview determine visitor and result delivery details, especially for an investigator who dies.

Review the complete report, then apply once. The bot publishes the night’s deaths with the configured reveals and opens Day 2 if the game has not ended. Do not post the GM action table or unearned investigative information publicly.

### Continue to the ending

Run subsequent days the same way: votes, lock, final count, night collection, preview and apply. Extend a deadline with `/host extend by:2h` if your rules allow it. Handle a dropout with `/host replace`, not by rerolling the entire game.

For an example Town ending, suppose later lynches eliminate both Mafia members and Boba while Town players remain alive. With automatic ending enabled, Town wins once no Mafia-kind players or killing third parties remain. If Boba instead meets a configured personal kill goal while alive, the outcome depends on that configured mode; do not substitute the legacy rule. For a custom adjudicated ending, declare it with `/host end winners:...`.

After the debrief and any archive copying, run `/game cleanup`. You have now completed the full hosting cycle without exposing the starting setup.

## Discord command reference

For current command help inside Discord, use **`/help`**. Choose a topic from its menu or select a particular command with `/help command:` to see its required/optional fields and fixed choices. These private help pages use the bot's registered command definitions and do not require an active game. Reading a command's help does not grant permission to execute it.

`[field]` below means optional; it is not literal Discord syntax. Choose options from the command’s fields/dropdowns. Player-target examples mean the actual Discord participant. Run commands in the relevant game channel or its game rooms so the bot can identify the game. Some personal commands also support DM use when the bot can identify the player’s game.

### Dashboard and game lifecycle

| Command | Purpose / example |
| --- | --- |
| `/mafia dashboard` | Get the theme-builder link. |
| `/game new theme [players]` | Open signups. Example: `/game new theme:Star Wars Mafia players:9`. |
| `/game signups` | Host repairs the existing game’s signup post/buttons without resetting players. |
| `/game players count` | Change intended signup size. Example: `/game players count:9`. |
| `/game add member` | Host adds a participant to signups. |
| `/game remove member` | Host removes a participant from signups. |
| `/game start` | Assign roles, create game rooms and begin the configured starting phase. |
| `/game cohost member [remove]` | Add or remove a non-player GM with full game controls and private-room access. |
| `/game status` | Show public phase, players and deadline; omits secret roles. |
| `/game cancel` | Host cancels the current game. |
| `/game cleanup` | Delete the completed/cancelled game’s created channels and roles. Copy wanted channel content first. |
| `/mafia config [admin_role] [host_role] [timezone]` | Server-administrator access/settings command. Ask the administrator if these need changing; ordinary hosting does not require it. |

### Player commands

| Command | Purpose / example |
| --- | --- |
| `/role` | Retrieve your own role privately. |
| `/learn [topic]` | Private interactive beginner lessons with fictional practice questions, navigation and retry feedback. No game or role assignment required. |
| `/help [topic] [command]` | General private command browser with player, night, hosting, GM and server-settings topics, individual usage and guide links. |
| `/vote target` | Cast/change your vote. Example: `/vote target:@Player`; choose No Lynch where allowed. |
| `/unvote` | Remove your vote. |
| `/votecount [day] [history]` | Current count or an earlier final count. Example: `/votecount day:1 history:True`. |
| `/votestats [scope] [private]` | Final daily votes or every vote cast. Complete host information is private; `private:False` requests the public version. |
| `/claim [character] [role] [note]` | State a public claim, not a verified assignment. Example: `/claim role:Cop`. |
| `/unclaim` | Withdraw your claim. |
| `/claims [history]` | Show claims, possible counterclaims and optional history. |
| `/abilities` | Show your action choices and remaining uses privately. |
| `/action [target] [target2] [note] [action]` | Queue your one personal action. Choose the named action when you have a menu. A new choice replaces the old one. |
| `/unaction [action]` | Cancel a personal night-action choice. |
| `/factionkill [target]` | Submit the shared kill as its carrier; omit target to cancel the queued faction kill. |
| `/quit` | Request a replacement. Your living slot remains until the GM handles it. |
| `/sub join` | Volunteer as a substitute. |
| `/sub leave` | Remove yourself from the sub list. |
| `/sub list` | View the substitute list. |
| `/notes edit [game_id]` | Open your own private notebook editor; saving replaces its contents. |
| `/notes view [game_id]` | Read/copy your notebook. |
| `/notes clear [game_id]` | Empty your notebook for the chosen game. |

### GM phase and deadline controls

| Command | Purpose / example |
| --- | --- |
| `/host actions` | Privately inspect submitted and missing night actions. |
| `/host closeactions` | Close night submissions early. |
| `/host reopen [until]` | Reopen submissions, optionally setting a new deadline. Example: `/host reopen until:1h`. |
| `/host resolve` | Preview night results; no application yet. |
| `/host day [ends]` | Apply the night and begin the next day. Example: `/host day ends:72h`. |
| `/host night` | Start night; during an active day this first resolves the plurality. |
| `/host endday [no_lynch]` | Resolve the current day; `no_lynch:True` forces No Lynch. |
| `/host deadline when` | Set/clear the phase deadline. Example: `/host deadline when:none`. |
| `/host extend by` | Extend an existing deadline. Example: `/host extend by:30m`. |
| `/host lock` | Lock public discussion manually. |
| `/host unlock` | Unlock as appropriate; can reopen an ended day if automatic night was off. Does not undo published information or deaths. |
| `/host announcement phase [text]` | Save/privately preview one-time opening flavor for the next matching transition. |

### GM player, access and ending controls

| Command | Purpose / example |
| --- | --- |
| `/host lynch player` | Force a player’s lynch. |
| `/host edit player [role] [character] [pm_text] [reset_uses]` | Privately change an assigned character/role or its PM during play; choose roles from the dropdown. |
| `/host addaction player name ability [uses]` | Add a named action choice; omit use limit for unlimited. |
| `/host editaction player action [name] [ability] [uses] [unlimited] [reset_uses]` | Change a choice and its total allowance; spent uses are preserved unless explicitly reset. |
| `/host removeaction player action` | Remove a choice, including the last personal action. |
| `/host kill player [cause] [at_dawn]` | Kill immediately, or queue an unconditional dawn death. Example: `/host kill player:@Player at_dawn:True`. |
| `/host modkill player [reason]` | Remove a participant through death; reason is included in the public notice. |
| `/host revive player` | Bring a dead slot back; consider information exposure first. |
| `/host replace player new` | Replace a living slot’s occupant. Example: `/host replace player:@Outgoing new:@Incoming`. |
| `/host reveal player mode` | Change a living slot’s death reveal: inherit, full role/faction, alignment, or character only. |
| `/host assistant member [scope] [player] [faction] [remove]` | GM-only scoped access grants. Example: `/host assistant member:@Helper scope:player player:@Player`. |
| `/host transfer new_host` | Hand off to someone who is not a living participant. |
| `/host end winners` | Declare the ending. Example: `/host end winners:Town`; separate multiple winner labels with commas. |

## Troubleshooting and FAQ

| Problem or question | What the GM should do |
| --- | --- |
| I cannot see my server in the dashboard. | Check that you signed in with the correct Discord account. Ask the server administrator to check your game-runner access and the bot’s presence. |
| Where do I make a theme private? | Open the theme. At the top: **Manage this theme → Who can see this design? → Private — only me**, then save. |
| Visibility is unavailable for this theme. | Only the recorded creator can change a saved design’s visibility. Make your own copy and save it with the desired visibility. |
| I saved the theme, but no signup or channels appeared. | Saving only stores a design. Use `/game new` to open signups; `/game start` creates game rooms. |
| The theme cannot be found. | Choose its saved entry in `/game new`’s dropdown, check the dashboard server and visibility, and save any unsaved draft first. |
| This player count is rejected. | Check the supported-count indicator and optional slots. A desired count is not necessarily a supported count. |
| There is already a game in this channel. | Inspect `/game status`. Continue that game or deliberately cancel it. Use `/game signups` only if its original signup post needs repair. |
| A player cannot join the main roster. | The seats may be full or play may have started. Join then puts them on the sub list; a running game needs a GM replacement decision. |
| A player did not receive a DM. | Have them use `/role`; check their private player–GM room and the host delivery warning. Never post the role publicly to fix this. |
| The PM warning lists `[GM: …]` notes. | Review the drafting notes and remaining PM text. The notes themselves are omitted from delivery, but the PM may still be unfinished. |
| Night’s deadline passed but dawn has not happened. | Expected: actions close, then the GM reviews `/host resolve` and applies the night. |
| The preview has an unexpected outcome. | Check selected action, carrier, remaining uses, modifiers, redirects, blocks and protection. Preview again after changes; handle manual effects yourself. |
| Can a menu role use two abilities in one night? | No. Only one choice, including carrying the faction kill. Multiple available pools do not change this. |
| A limited action was blocked. Should its shot return? | The bot spends the selected personal-action use on application even if blocked or unsuccessful. Write this into your rules. |
| A claimed role appears twice. Is the bot revealing duplicate setup roles? | No. Claims record what players state. A counterclaim warning is not verification against the hidden setup. |
| Vote statistics show unknown alignments. | Public mid-game stats deliberately hide unrevealed information, including character-only death reveals. |
| A player can still talk after the lock. | Check the host warning and ask an administrator to inspect permissions. Administrator accounts/server owners bypass Discord channel denies. |
| An announcement is posted but not pinned. | Read the host warning. An administrator may need to address permissions or the channel’s pin limit. The bot does not delete old pins to make space. |
| A special win was not detected. | Confirm whether it is automated. Jester, Survivor and other nonstandard conditions need the GM’s `/host end` ruling. |
| An AI request fails. | Your draft remains available. Simplify the request or wait before retrying. Ask the bot administrator if service availability or AI-account access needs attention. |
| Can I revise a running game by editing its saved theme? | No. Existing games retain their creation snapshot. Use supported live host controls; edit the saved theme for future games. |
| Can I inspect someone else’s `/notes`? | No. Player notebooks are private to their owner, including from GMs and assistants. Ask the player to share voluntarily if your rules require it. |
| The bot was briefly offline. | Games persist. Passed deadlines are handled after reconnecting. Check phase/deadline before manually advancing again. Escalate continuing outages to the bot administrator. |
| I want an exact rollback. | There is no general undo command for an applied night or public information. Lock discussion if needed, explain the correction and use specific host controls where appropriate. |
| Can I post this entire guide to players? | Share relevant player instructions. Keep your active setup, the Star Wars spoiler table and GM-only reports out of the public game channel. |

## A short message to pin for players

Copy this short section into your game channel and adapt the rules to your game:

> **Playing Mafia with The Modfather**
>
> Join through the signup post. If the game is full or has started, Join adds you to the sub list.
>
> Use `/role` for your private role and `/abilities` for actions and remaining uses. Keep role information private unless you intentionally claim it.
>
> Vote with `/vote` and remove a vote with `/unvote`. Use `/votecount` to check the count. Stop posting when the day ends and the channel locks.
>
> At night, use `/action` and choose the appropriate action from your menu. You may make only one action choice per night, including carrying a faction kill. You can change it until actions close. The assigned kill carrier uses `/factionkill`.
>
> `/claim` records a public claim; the bot does not confirm it. `/notes edit` gives you a private notebook of up to 4,000 characters.
>
> Need to leave? Use `/quit` or Leave to request a replacement; the GM will arrange it. Substitutes can use `/sub join`. Ask the GM about rulings, deadlines and anything unclear in your role PM.

---

Maintainer note: this guide describes the command definitions and behavior in this repository. Older screenshots may show controls that have moved or been removed. This is hosting documentation; installation, hosting, billing and API-key instructions belong in the administrator README.
