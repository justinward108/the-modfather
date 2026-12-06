# 🎭 The Modfather

A Discord GM assistant for themed, forum-style Mafia games, plus a web dashboard for building the themes.

**Hosting a game? Read the [GM’s Guide to The Modfather](docs/GM_GUIDE.md)** — theme design, AI drafts and revisions, private designs, running days/nights, interventions, a Star Wars Mafia walkthrough and the complete command reference. No server setup required.

**New to playing? Read the [beginner’s player guide](docs/PLAYER_GUIDE.md)** — Town, Mafia and independent play, voting, actions, claims and fair play, without setup spoilers.

- **Themes.** Each faction's roster is a list of character + role pairs ("Dr. Melfi — Doctor"). Roles come from the full Mafia Universe role database (all 475) or are custom roles you write. You can set modifiers (Bulletproof, 1-Shot, Strongman, Ninja…), vote weight and the role PM per character.
- **Role PMs.** Every role has a starter role PM. One click drops a full draft into a character's PM, with placeholders for the character, role and faction and a spot for the character blurb. The GM edits it, and that edited text is what the player gets by DM.
- **Flexible player counts.** Any slot can be "only with N+ players", so one theme covers several player counts. The dashboard shows which counts a theme supports.
- **Deadlines.** Each day has a fixed end date and time. When it passes, the most-voted player is lynched, the channel locks and the night starts. Night actions are due by a deadline. After it, `/action` closes and the host turns the night around whenever they're ready. Reminders go out before each deadline.
- **Secret setups and claims.** Signups and the game opening never list the roles. Players get their own role privately. Claims are recorded without confirming that a character/role exists, exposing a hidden pairing or reporting how many copies of a role are in play. Duplicate stated claims and claims of publicly dead characters can be highlighted without confirming the setup.
- **Votes.** Majority lynch, with vote weights, Hated/Loved thresholds, No Lynch, and `VOTE: name` text votes. **When a lynch is reached the game channel locks immediately.** The final count of every day is saved, so you can look up any earlier day's votes, plus the order votes came in.
- **Vote stats.** Each player's votes on Mafia vs not Mafia. Mid-game, players only see votes on flipped players, so nothing hidden leaks; the host sees everything privately; after the game, everyone sees everything.
- **Nights.** Host-assisted. Players send actions privately. The bot resolves the common abilities itself and lists the rest for the host. Nothing is applied until the host presses Apply.
- **When things go wrong.** There's a substitute list. `/host replace` hands a slot to a new player along with its votes, claim, night action and role. You also get `/quit`, automatic replacement requests when a player leaves the server, modkills, revives and host transfer. If a player's DMs are closed, their results go to the host channel, and `/role` always works. Games are saved in SQLite and resume after a restart.

---

## Commands

**Players**

| Command | What it does |
|---|---|
| `/learn [topic]` | Private interactive beginner lessons, faction explanations and practice questions; no real game actions or AI charges |
| `/help [topic] [command]` | Private player/GM command browser; choose a topic or look up a command's current options |
| `/role` | See your role PM (only you can see it) |
| `/vote target` · `/unvote` | Voting. You can also type `VOTE: name` / `UNVOTE` in the game channel |
| `/votecount [day] [history]` | Today's live count, or the final count and outcome of any earlier day. `history` lists every vote and unvote in order, with times |
| `/votestats [scope]` | Each player's votes on Mafia vs not Mafia, as a table with a % on Mafia. Final vote of each day by default, or every vote cast |
| `/claim character role note` | Claim a character, a role, or both (all optional, with autocomplete) |
| `/unclaim` · `/claims [history]` | Withdraw a claim · show the claims board, counterclaims and history |
| `/abilities` | See all your available actions and remaining uses privately |
| `/notes edit [game_id]` · `/notes view [game_id]` · `/notes clear [game_id]` | Edit, read/copy or clear your own persistent notebook; maximum 4,000 characters per player per game |
| `/action target [target2] [note] [action]` · `/unaction [action]` | Choose or cancel your one night action; a new choice replaces the old one, until actions close |
| `/factionkill target` | Send your faction's night kill |
| `/quit` | Ask to leave. The host is told and the sub list is pinged |
| `/sub join` · `/sub leave` · `/sub list` | Substitute list |
| `/game status` | Who's alive/dead and the current deadline; secret roles are omitted |

**Hosts**

| Command | What it does |
|---|---|
| `/game new theme [players]` | Open signups in this channel (Join / Leave / Sub list buttons) |
| `/game signups` | Restore the current signup message and buttons, retaining everyone already joined |
| `/game players count` · `/game add` · `/game remove` | Change the player count during signups; add or remove people |
| `/game start` | Assign roles, DM role PMs, create the host channel, dead chat and faction chats |
| `/game cohost member [remove]` | Add/remove a full co-host; all game controls and private GM/player/faction rooms, separate from assistants |
| `/host deadline when` | Set when the day ends, or when night actions are due: `Nov 24 8pm`, `fri 9pm`, `2026-11-24 20:00`, `48h`, or `none` |
| `/host extend by` | Push the deadline back: `2h`, `1d`, `30m` |
| `/host closeactions` · `/host reopen [until]` | Close night actions early (e.g. everyone's in) · reopen them for a late action |
| `/host resolve` | Preview the night: deaths, results, what needs your ruling. Button: **Apply & start the day** |
| `/host day [ends]` | Apply the night and start the next day, optionally with a specific end time |
| `/host night` · `/host endday [no_lynch]` · `/host lynch player` | End the day now (plurality) and start the night · end the day · force a lynch |
| `/host actions` | List the night actions sent so far, and who's missing |
| `/host edit player [role] [character] [pm_text] [reset_uses]` | Change an assigned character/role privately in a running game |
| `/host addaction` · `/host editaction` · `/host removeaction` | Add, alter or remove live action choices and their total use limits; preserve spent uses by default |
| `/host reveal player mode` | Override a living player's death reveal: theme/slot default, role, alignment or character only |
| `/host announcement phase [text]` | Save and privately preview opening flavor text for the next day/night transition; no immediate public post |
| `/host assistant member scope [player] [faction] [remove]` | GM only: grant player support, faction support or non-player GM overview; remove all assignments with `remove:True` |
| `/host kill player [cause] [at_dawn]` | Kill now, or queue the kill into tonight's deaths (it can't be blocked) |
| `/host modkill` · `/host revive` · `/host replace player new` | Handle inactive players, mistakes and replacements |
| `/host lock` · `/host unlock` | Manual channel lock. If auto-night is off, unlocking a day you ended by mistake reopens voting |
| `/host end winners` · `/host transfer new_host` · `/game cancel` · `/game cleanup` | Finish, hand off, cancel, delete the game's channels and roles |

**Dashboard access**: the configured host role, admin role, or Manage Server can build themes and host games. `/mafia dashboard` opens it. `/mafia config admin_role host_role timezone` remains admin-only.

### How a timed game runs

`/game new` posts the signup embed and three buttons as a **public message in the channel where it is run**. Its private command reply links directly to that post. Choose the saved theme from the autocomplete dropdown or enter its exact name; the requested player count must be supported by that theme. A private warning about unfinished role PMs does not mean signups failed.

The original signup post is kept in place throughout the game. When seats are full, Join adds the person to the sub list. Starting a game changes its heading to **Signups closed**; Join and Sub list still accept substitutes, and Leave removes a sub entry or requests a replacement for a living player. The GM handles the replacement before that player leaves their slot. Buttons are shared by everyone, so membership is checked privately when clicked. Finishing or cancelling disables all three buttons; the post is not deleted. Cleanup also leaves the original main-channel signup record alone.

If a signup post is actually missing, or its buttons are missing, the GM can run `/game signups` in the same channel. This repairs the existing post first and creates a replacement only when the original message was deleted or never posted, without cancelling the game or losing joined players. Retrying `/game new` during the same signup also recovers it. Reconnecting the bot repairs missing signup posts automatically. The recovery command never reopens signups after the game has started. Permission failures give a private, actionable message and retain the game for recovery instead of silently blocking future attempts.

Dead players may join the sub list, but returning to play requires the GM to use `/host replace player new` for a living replacement slot. A former Town player may return as Town or Mafia; anyone who has played Mafia in this game cannot return as Town, including after intervening replacements. Other faction combinations remain the GM's decision. Remove assistant assignments before returning an assistant to play. The old dead slot and voting history remain intact, and the new life inherits the replacement slot's abilities and remaining uses. The bot updates faction/dead-channel access and keeps the returning player's old private room read-only. Their private notebook stays with their account under the same 4,000-character limit.

1. **Day N** starts with a deadline: the theme's day length (e.g. 48h), optionally moved to a set clock time like 8pm. The host can set an exact one with `/host day ends:` or `/host deadline`. Discord shows every deadline in each reader's own timezone.
2. Reminders post before the deadline (default: 24h and 1h).
3. If someone hits majority, they're lynched and the channel locks right away. Otherwise, at the deadline, the most-voted player is lynched (ties follow the theme's tie rule).
4. The night starts automatically (this can be turned off) with an action deadline. The host is told when every action is in, and the 1-hour reminder lists who's missing.
5. At the action deadline `/action` closes. The host gets the preview with an **Apply** button, rules on anything marked for them, and applies whenever they're ready. Then the next day starts.

The bot checks deadlines every 20 seconds. If it's offline when a deadline passes, it handles that deadline as soon as it's back.

### Vote stats

`/votestats` shows, for each player: votes on **Mafia**, votes on **not Mafia** (Town and third parties), **No Lynch** votes, **?** votes, and **% on Mafia** = Mafia ÷ (Mafia + not Mafia).

- **Scope.** By default each player's final vote of each finished day counts once. "Every vote cast" counts each vote, including ones that were changed.
- **What players see mid-game.** A vote only counts as Mafia or not Mafia once its target has died and flipped. Votes on anyone still hidden show as **?**. If the theme reveals only the character on death, every vote stays **?** until the game ends.
- **The host** (and admins who aren't playing) see every faction, in a private reply. They can pass `private:False` to post the public version.
- **After the game ends**, everyone sees the full breakdown.
- Stats follow the character's slot, so a replacement inherits the slot's votes, and the table notes who held the slot before.

### What the bot resolves by itself

Kill, strong kill, protect (Doctor), bodyguard, roleblock, jail, alignment check (including Insane/Naive/Paranoid Cop), role check, track, watch, bus drive, redirect and commute. Passives: Godfather (reads innocent), Miller (reads guilty), Bulletproof, Ninja, Macho, Roleblock Immune, Strongman, Lynchproof, Hated, Loved, Doublevoter, Triplevoter, X-shot, odd/even night, non-consecutive, loyal and self-target.

Order each night: commute → jail/roleblock (all at once, so a blocked roleblocker's block still lands) → bus drivers → redirectors → protection → kills → investigations.

All other roles are tagged **host rules** in the dashboard. Players still send actions with `/action`. The night preview lists those actions under "Needs your ruling". You apply the effects with `/host kill` etc. and DM the results yourself.

**Win checks:** Town wins when no Mafia-type players and no killing third parties remain. A Mafia-type faction wins at half the living players or more with no other killers left. Killing third parties keep the existing alone/1-on-1 rule unless their character is configured for **sole survivor only** or **a personal kill total while alive**. Anything else (Jester, Survivor, custom wins) is the host's call with `/host end`. Auto-ending can be turned off per theme.

---

## Role PMs

Every one of the 475 roles has starter ability text, written for this bot (it doesn't copy Mafia Universe's own role texts). Each is labeled by how sure the wording is:

| Label | Count | Meaning |
|---|---|---|
| standard | 48 | Well-established meaning across forum Mafia sites |
| typical | 41 | The common version; sites differ |
| check text | 386 | A best reading of the role's name and MU type tags. **Confirm the ability before using it.** |

In the dashboard, open a character's **Role PM** and click **Insert starter PM**, or use **Starter PMs for empty slots** to fill them all at once. A starter looks like:

```
You are **{character}**.
[GM: a line or two about who {character} is in this story.]

You are the **{role}**, aligned with the **{faction}**.
Each night, protect one player from night kills.

You win when every threat to the Town is dead.
```

- `{character}`, `{role}`, `{faction}` and `{player}` are filled in when the PM is sent, so renaming a character later doesn't break the PM.
- Lines containing `[GM: …]` are notes for you and **are never sent to players**. *check text* roles get an extra `[GM: …]` line reminding you to confirm the ability.
- The preview beside the editor shows exactly what the player will see.
- Under the PM, the bot adds the parts that must be accurate: which commands to use at night, the faction kill, teammates and vote weight.
- `/game new` and `/game start` warn the host about any PMs that still have GM notes.

Characters with no PM get a basic card built from the role's starter text.

---

## Setting up

### 1. Discord application

1. Go to https://discord.com/developers/applications → **New Application** → name it **The Modfather**.
2. **Bot** tab → *Reset Token* → copy it (`DISCORD_TOKEN`). Under *Privileged Gateway Intents*, turn on **Server Members Intent** and **Message Content Intent**. Message Content is only needed for `VOTE: name` text votes; if you leave it off, set `TEXT_VOTES=false`.
3. **OAuth2** tab → copy the *Client ID* and *Client Secret*. Add the redirect `https://YOUR-DOMAIN/callback`.
4. Invite the bot (replace CLIENT_ID):
   `https://discord.com/oauth2/authorize?client_id=CLIENT_ID&scope=bot+applications.commands&permissions=2251800082213968`
   (View Channels, Send Messages, Embed Links, Read History, Add Reactions, Manage Channels, Manage Roles, Manage Messages and Pin Messages.) Existing installations must also grant Pin Messages in the game channel.
5. In Server Settings → Roles, drag the bot's role **above** the roles it should manage. Discord won't let it change roles that sit above it.

### 2. Linode

You need an Ubuntu 22.04/24.04 Linode and a DNS **A record** for the dashboard's subdomain (e.g. `mafia.poor.camp`) pointing at the Linode's IP. Then, on the Linode:

```bash
git clone https://github.com/justinward108/the-modfather.git && cd the-modfather
sudo bash deploy/install.sh mafia.poor.camp
sudo nano /opt/modfather/app/.env      # token, client id/secret, PUBLIC_URL, SESSION_SECRET, DEFAULT_TIMEZONE
sudo systemctl start modfather
journalctl -u modfather -f             # watch the logs
```

`install.sh` installs Python and Caddy (HTTPS certificates are automatic) and creates a `modfather` system user. The bot and dashboard run as one systemd service, and the database lives in `/opt/modfather/data/`. To update later, run `git pull && sudo bash deploy/update.sh`. It backs up the database, then restarts, and running games resume, deadlines included.

Slash commands registered globally can take up to an hour to show up the first time. Set `DEV_GUILD_ID` to your server's id for instant registration while testing.

### 3. Running on your own machine

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env               # PUBLIC_URL=http://localhost:8080, redirect http://localhost:8080/callback
python -m modfather
pytest                             # engine, dashboard and Discord-flow regression tests
```

The role catalog is generated from `tools/`: `python tools/make_catalog.py tools/mu_roles.txt modfather/data/roles.json`. To improve a role's starter text, edit `tools/role_texts_*.py` and rerun that command.

---

## Building a theme

1. `/mafia dashboard` → log in with Discord → pick the server → **New theme**.
2. Under each faction, click **+ Add role to …**, search the role list and add roles. Then type a character name for each. "Shown as" renames the role for flavor (e.g. *Godfather* shown as *Boss of Bosses*).
3. Click **Starter PMs for empty slots**, then open each **Role PM**: write the character blurb, confirm any *check text* ability, and delete the `[GM: …]` lines.
4. Set "Only with N+ players" on optional slots. The bar at the bottom shows the player counts the theme supports.
5. Under **Deadlines**, set the day length, the night action deadline, an optional clock time and reminders.
6. Save, then run `/game new` in Discord.

### Generate a theme from a description

In the dashboard, choose **Generate with AI**, enter **5–30 players**, and describe the setting, difficulty and mechanics you want. For example: “A beginner-friendly spaceship mystery for 9 players, with investigation, protection and mostly simple roles.” The generator opens an editable, private, unsaved draft containing exactly that many characters, faction assignments, automated action menus and use limits, role PMs, and day/night announcements. Only one action per player per night is allowed, including carrying the shared faction kill.

Review the GM balance notes and every role before saving. Generation checks the theme structure and supported actions; it does not guarantee balance or that the prose perfectly matches the mechanics. Unsupported requests are called out in the private review notes. The public setup stays secret. Nothing is posted to Discord or added to saved themes until you save the draft and explicitly create a game.

You can optionally choose **Town**, **Mafia**, and/or **Third Party** before generating. Leave all unchecked for AI choice; an explicit selection must include Town and at least one opposing faction. The draft must give seats to every selected faction and cannot introduce unselected factions. Third Party currently generates independent killers with automated win conditions. Generated games retain a Town majority over all opposition combined.

Use **Add must-have role** to reserve any number of the player slots for supported catalog roles, optionally choosing each role's faction. Add duplicate rows for multiple copies. The AI chooses the remaining roles and any unspecified factions. Required roles keep their actual catalog mechanics rather than AI-invented replacements. Your required roles cannot exceed the player count, and their factions must agree with an explicit faction selection. The description, faction selection and must-have role preferences are sent to OpenAI; no existing private design is sent.

The server owner enables this by adding `OPENAI_API_KEY` to `/opt/modfather/app/.env` and restarting the bot. `OPENAI_MODEL` defaults to `gpt-4.1-mini` and can be changed to another model supporting the Responses API and structured JSON output. Keep the key on the server; never paste it into Discord or commit it. The API uses the configured OpenAI account's credits. Only the entered description and player count are sent, together with the app's mechanics instructions; existing games, private designs, Discord identities and player notes are not sent. Requests use `store: false`. The integration follows the [OpenAI Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create).

Generation allows one request per minute per runner/server and two simultaneous requests across the bot. It times out after 150 seconds, does not retry paid requests automatically, and leaves existing saved designs untouched if the provider refuses, fails, or returns an invalid draft. The rest of the dashboard works without an API key.

### Moderator controls

Character mechanics also include **Automatically resurrect at the next dawn, once per game**. Normal lynches and night deaths schedule the return; host kills/modkills bypass it. Pending players are denied dead chat and cannot act, assist or enter another replacement slot. Returns happen before dawn win checks, retain used shots and persist through restarts; the spent return follows the slot through replacements. See the [GM guide](docs/GM_GUIDE.md#automatic-resurrection).

At the top of an open theme, **Manage this theme** contains **Who can see this design?**, **Save theme / Save changes**, and **Delete theme / Discard draft**. Select **Private — only me** or **Shared — this server’s game runners**, then save. Only the creator can change a saved design's visibility; other runners can make their own copy. Deleting a saved design asks for confirmation and does not change games already created from it.

**Update with AI** revises the current theme, including unsaved edits, from a follow-up request. It sends that design's private details and the request to OpenAI using the server API account. The AI applies targeted changes, which are validated before appearing as an unsaved draft. Review and explicitly save to keep them. **Undo AI update** restores the version before the latest revision (and discards edits made since that revision). Existing saved designs and running games are untouched until the appropriate explicit save/game operation. AI cannot change a theme's identity, owner or visibility. Revisions share generation's cooldown, concurrency limits and timeout.

In **Custom roles**, use **+ Add night action** to build a reusable action menu: give each action a name, choose its effect (Roleblock, Kill, Protect, Jail, an investigation, etc.), and set an optional use limit. Those effects use the normal automatic resolver; only **Host resolves by hand** requires a manual ruling. Every character assigned that role inherits the menu, with separate use pools for each character. Existing custom roles with a single default ability continue working. A character-specific action menu takes precedence over the custom role’s defaults. Players still choose only one action per night, even when their custom role has several available effects.

Open **Death reveal, night actions & killer win** under a character:

- **Death reveal** overrides the theme for that character. Character only hides both role and faction; other deaths can still reveal normally. `/host reveal` can change a living player's override during a game. Flips, status, public vote stats and dead-role claim checks respect the effective reveal. A published death reveal cannot be retracted. Older versions may already have disclosed a roster; this version never publishes it at signups or game start.
- **Available night actions** is a menu: for example, unlimited Jailkeeper plus a one-off investigation and a five-use protection. Adding the first extra action preserves the role's original action. Each named action has its own use pool; blank means unlimited. Players choose **only one action per night**, using `/action action:` autocomplete, and can see all choices with `/abilities`. Selecting another action replaces the queued choice without spending either use. Carrying the faction kill also uses that player's nightly choice. The chosen personal action spends one use when the host applies the night, even if blocked or unsuccessful; previews and cancellations spend none. Existing single-action roles and 1/2/3-shot modifiers remain compatible. Action usage follows the character through replacements and restarts. An empty menu restores the role's default action.
- **Killing third-party wins** can require being the sole living player, or reaching a specified number of successful personal kills while still alive. The kill-total mode replaces the survival/parity rule. Protected or blocked attempts, host kills and faction kills do not count; a bodyguard killed instead of the intended target does count. A victim is credited to the first lethal personal action in resolution order, so duplicate attacks do not double-count. Kills follow redirects and persist through replacement/restart. The host retains the usual auto-end toggle and manual `/host end` control.

### Day and night announcement workshop

At the bottom of the builder, write and preview reusable opening text for day and night. Supported placeholders are `{theme}`, `{day}`, `{alive}`, `{majority}` and `{deadline}`; `{{` and `}}` print literal braces. Previews use labeled sample values and do not post to Discord. Saving keeps the templates in the theme; the bot inserts the actual phase values when that phase starts, including Day 1/Night 0. Automatic death announcements, voting instructions and deadlines are always retained.

For a specific running-game phase, `/host announcement phase:day text:...` privately previews and saves a one-time draft for the next day transition; choose `night` for the next night. An empty draft suppresses flavor text for that transition. These drafts survive restarts and are consumed once, after which the theme template applies again. Live draft previews use the current alive count; final counts/deadlines are filled at transition. Announcement templates cannot reference roles, factions or arbitrary objects, and custom text cannot ping Discord users or roles.

### Private designs

Set **Design visibility → Private — only me** to hide a new design from every other runner, including dashboard admins. Ownership comes from the logged-in creator, not submitted form data. Other runners cannot list, retrieve, edit, delete or start a private theme by guessing its id; it is also omitted from their Discord theme autocomplete and recent-games list. A private game's host controls and unrevealed roster/stats are not exposed through another runner's admin access. The game's own public roster, claims and endgame reveal still follow its gameplay settings.

Shared designs remain collaborative, but only their creator can change visibility. Older themes without a recorded creator remain shared; use **Make my own copy**, save that copy and mark it private. Existing games keep their original theme snapshot; changing a saved design's visibility cannot retract details already published or change another existing game's access policy. This is app-level privacy, not protection from someone with direct server/database access.

### Automatic pins and immediate locks

The bot pins signups, the game opening, day/night announcements, custom phase text, night-death reports, lynches, deadline changes, replacements and other public game announcements. It also posts and pins one **final voting result** for every finished day, including a no-lynch day or a game ended mid-day. Individual votes, unvotes and live vote-count queries are not pinned. Private role messages, notes, action choices and GM reports are not added to the public pins. Faction phase notices are pinned only inside their own faction channel. Long announcements pin each message part.

Pinning needs [Pin Messages](https://discordpy.readthedocs.io/en/stable/api.html#discord.Message.pin). If permission or Discord's pin limit prevents a pin, the announcement stays posted and the bot privately informs the GM. It never removes older pins to make space.

As soon as a lynch is reached, voting closes in the game engine and the bot applies the channel lock **before** sending or pinning any result. It changes the relevant role and member overwrites in one request, with explicit player denies to defeat conflicting non-admin role/member allows. Dead players and former occupants stay muted; the GM and bot retain speaking access. Existing thread replies and thread creation are denied to players during the lock. Failed bulk updates trigger individual-permission attempts and a private GM warning if the lock remains incomplete. Original channel overwrites are saved and restored when the game ends.

Discord accounts with **Administrator** (including the server owner) bypass channel overwrites. The bot warns the GM about Administrator players when locking. Use ordinary player roles for playing accounts; a bot cannot enforce a channel mute against Discord's Administrator bypass. See [Discord's permission rules](https://github.com/discord/discord-api-docs/blob/main/developers/topics/permissions.mdx).

### Private player notebooks

`/notes edit` opens a private editor prefilled with your current notes. Each player has exactly one notebook of **at most 4,000 characters per game**, enforced in both the editor and database write path. Saving replaces the notebook; it does not create another unlimited page. `/notes view` shows the text privately for reading or copying, and `/notes clear` empties your own notebook. Simultaneous stale edits cannot overwrite a newer revision; the bot returns the unsaved draft privately so it can be copied.

Notes are separate from role PMs, shared player–GM rooms and game snapshots. GMs and assistants cannot view another user's notebook through the bot or dashboard. Notes belong to the Discord account, so a replacement does not inherit the prior player's notes. They survive bot restarts and game completion. Run the commands in the current game, or use `game_id` (shown in the private notebook header) to access an older game you participated in. Outside an active game, the latest notebook is used. Games are isolated by server and note owner; clearing one notebook does not clear another player's or another game's notes.

### Secret roles, channels and assistants

The role roster is never included in signups or the game-start post, even for old themes that enabled the former open-setup setting. `/game roster` is not registered at all, so it is absent from the player command list. The GM receives the full role assignment list in the private host channel. Character/role claim autocomplete uses only claims already stated and public death reveals, not the hidden setup. Claims are not verified against the setup, and public status/vote displays hide living characters. Failure to deliver private host information never falls back to a public message. Updating and restarting the bot resyncs the command list with Discord and removes the old subcommand.

Each game creates **dead-chat**, a private channel for **every non-Town faction**, and individual **player–GM rooms**. No Town faction chat is created. The bot copies role messages, night results and submitted/cancelled personal actions into the player's private room; players can also talk there with the GM. Private bot DMs remain available, but extra people cannot be added to a bot DM, so the server rooms provide shared assistance. Missing rooms are repaired when a running game reconnects.

Only the game's GM can assign assistants:

- `/host assistant member:@Helper scope:player player:@Player` grants access to that player's private GM room. The helper does not gain the host room, another player's room, or faction chats.
- `/host assistant member:@DeadMafia scope:faction faction:Mafia` lets a **dead Mafia member** read and speak in Mafia chat to help their surviving teammates. They remain dead and cannot vote or act. Town has no faction channel, so Town assistance is assigned to individual players. The GM explicitly chooses which character types and support targets are permitted under the game's rules; a dead player's original faction does not automatically grant access to any room.
- `/host assistant member:@Helper scope:gm` gives an outside, non-player helper the GM overview and all game rooms. Dead players cannot receive this whole-setup scope. Assistants do not receive GM mutation commands, even if they have the server's admin role.
- `/host assistant member:@Helper remove:True` removes that member's assistant grants and restores normal permissions. A dead faction member becomes read-only in their faction chat again and retains dead chat. Assistants cannot sign up or replace a living player while assigned; remove their grants before attempting a revival.

A helper can receive more than one explicit player/faction assignment. Assignments persist through restarts; player support follows a slot through replacements. Living players can never be assigned as assistants. Discord server administrators retain their platform-level permissions independently of these app controls.

---

## Known limits

- **Not yet run against a live Discord server.** Full games, including deadlines, are tested against fake Discord objects that copy discord.py's interfaces. Real-world differences (role hierarchy, rate limits when creating channels, slow global command sync) will only show up on a real server. Do a test game with a few alts first.
- **Starter role texts:** 386 of 475 are labeled *check text* because they're best readings, not confirmed mechanics. The GM confirms them when writing the PM.
- **Role names** are copied as the MU database page shows them. A few (*Elimination Bait*, *Eliminated*, *Executioner BA*) look like that site's renamed versions of "lynch" roles; I haven't confirmed what they were originally called.
- **Win detection** covers Town, Mafia-type factions and a lone killer. Other wins are called by the host.
- One game per channel. Several games can run at once in different channels.
