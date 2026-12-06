"""General command help, derived from registered commands without game-state access."""
import discord
from discord import app_commands


TOPICS = {"overview":"Getting started", "players":"Player commands", "night":"Night actions",
          "hosting":"Starting and managing games", "gm":"GM controls", "admin":"Server settings"}
PLAYER_GUIDE = "https://github.com/justinward108/the-modfather/blob/main/docs/PLAYER_GUIDE.md"
GM_GUIDE = "https://github.com/justinward108/the-modfather/blob/main/docs/GM_GUIDE.md"


def commands(cog):
    result = []
    for root in cog.get_app_commands():
        if isinstance(root, app_commands.Group):
            result.extend(c for c in root.walk_commands() if isinstance(c, app_commands.Command))
        else:
            result.append(root)
    return sorted(result, key=lambda c:c.qualified_name)


def category(name):
    if name in ("help", "learn"): return "overview"
    if name in ("abilities", "action", "unaction", "factionkill"): return "night"
    if name.startswith("host "): return "gm"
    if name == "mafia config": return "admin"
    if name.startswith("game ") and name != "game status" or name == "mafia dashboard": return "hosting"
    return "players"


def page(cog, owner, topic="overview", command=None):
    registered = commands(cog)
    embed = discord.Embed(title="The Modfather · Help", color=0xC8423B)
    if command:
        selected = next((c for c in registered if c.qualified_name == command.strip().lstrip("/")), None)
        if selected is None:
            embed.description="I couldn't find that command. Choose it from `/help`'s command suggestions, or select a topic below."
        else:
            embed.title=f"Help · /{selected.qualified_name}"
            embed.description=selected.description
            required=" ".join(p.display_name if p.required else f"[{p.display_name}]" for p in selected.parameters)
            embed.add_field(name="Usage",value=f"`/{selected.qualified_name}{' ' if required else ''}{required}`",inline=False)
            for p in selected.parameters:
                desc=p.description if p.description and p.description!="…" else "Choose or enter a value in Discord's command field."
                choices="; ".join(c.name for c in p.choices)
                if choices: desc+="\nChoices: "+choices
                embed.add_field(name=p.display_name+(" (required)" if p.required else " (optional)"),value=desc[:1024],inline=False)
            embed.set_footer(text="[Brackets] mean optional · Commands still enforce their normal permissions and phase rules")
    elif topic=="overview":
        embed.description=("**New player?** Use `/learn` for private interactive lessons and practice.\n"
            "**Playing?** Use `/role` for your private role, `/abilities` for actions, `/vote` for voting and `/game status` for the phase.\n"
            "**Hosting?** Open `/mafia dashboard`, save a theme, then `/game new` and `/game start`.\n\n"
            "Choose a topic below for command lists. Use `/help command:` to look up a particular command and its options. "
            "No game is required to read help. This guide does not reveal any secret setup.")
    else:
        embed.title+=" · "+TOPICS.get(topic,TOPICS["overview"])
        embed.description=("These controls require the appropriate host/admin permissions. Assistants are not full hosts."
                           if topic in ("gm","hosting","admin") else "Use commands in the relevant game channel. Personal role/action information stays private.")
        lines=[f"`/{c.qualified_name}` — {c.description}" for c in registered if category(c.qualified_name)==topic]
        text=""
        for line in lines:
            if len(text)+len(line)+1>1000:
                embed.add_field(name="Commands",value=text,inline=False);text=""
            text+=("\n" if text else "")+line
        if text: embed.add_field(name="Commands",value=text,inline=False)
        if topic=="night": embed.add_field(name="Remember",value="Only one action choice per player per night, including carrying the shared kill. `/host resolve` previews; applying commits results.",inline=False)
        embed.set_footer(text="Use /help command: to see a command's required and optional fields")
    view=discord.ui.View(timeout=None)
    view.add_item(discord.ui.Select(placeholder="Choose a help topic",custom_id=f"help:{owner}",
        options=[discord.SelectOption(label=label,value=key,default=not command and key==topic) for key,label in TOPICS.items()]))
    view.add_item(discord.ui.Button(label="Player guide",url=PLAYER_GUIDE))
    view.add_item(discord.ui.Button(label="GM guide",url=GM_GUIDE))
    return embed,view


async def handle(cog, inter, custom_id):
    try:
        owner=int(custom_id.split(":")[1])
        if owner!=inter.user.id:
            await inter.response.send_message("Run `/help` to open your own private command guide.",ephemeral=True)
            return
        topic=inter.data["values"][0]
        if topic not in TOPICS: raise ValueError()
        embed,view=page(cog,owner,topic)
        await inter.response.edit_message(embed=embed,view=view)
    except (ValueError,IndexError,KeyError,TypeError):
        await inter.response.send_message("Run `/help` to open a fresh command guide.",ephemeral=True)
