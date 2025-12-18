import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

WELCOME_CHANNEL_ID =1451188961249722500

@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user}")

@bot.event
async def on_member_join(member):
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel:
        await channel.send(
            f"🎉 Welcome {member.mention} to **{member.guild.name}**!"
        )

bot.run(os.getenv("MTQ0NDI1NTY0NDA5NzE4NzkyMA.G7Cmc4.yUk2CBld1rzjD4jjR222CAQO48rpkoSYsgxGoc"))
