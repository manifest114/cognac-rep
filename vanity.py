import discord
from discord.ext import commands

TOKEN = "MTQ4ODE2NDQ0MzIwNzYzNTIyNQ.GAVJ-J.0kVVn421z3p0Y3J-WfPdOfO0C3Iz2nEF00G3uk"
GUILD_ID = 1369690311189725377
ROLE_NAME = "pic"
KEYWORD = "/cognac"
CHANNEL_ID = 1488160738299089017

intents = discord.Intents.default()
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_presence_update(before, after):
    if after.guild is None:
        return

    guild = after.guild
    role = discord.utils.get(guild.roles, name=ROLE_NAME)
    channel = bot.get_channel(CHANNEL_ID)

    if not role or not channel:
        return

    # Get custom status
    custom_status = None
    for activity in after.activities:
        if isinstance(activity, discord.CustomActivity):
            custom_status = activity.name
            break

    # Only ADD role + send message
    if custom_status and KEYWORD.lower() in custom_status.lower():
        if role not in after.roles:
            await after.add_roles(role)

            await channel.send(
                f"💕 {after.mention} got pic perms for repping {KEYWORD}!"
            )

    else:
        # Remove role silently (no message)
        if role in after.roles:
            await after.remove_roles(role)

bot.run(TOKEN)