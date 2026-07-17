import os
import random
import asyncio
import discord
from discord.ext import commands, tasks

# Put your Discord channel IDs here
TEXT_CHANNEL_1 = 1527801798700699778
TEXT_CHANNEL_2 = 1527809721380376577  

# Put your voice channel IDs here
VOICE_CHANNEL_1 = 1522232368096739573  
VOICE_CHANNEL_2 = 1481973074395005009  


LINES = [
    "Hee-hee! 🕺",
    "Shamone!",
    "Ow!",
    "Woo!",
    "Aow!",
    "Ch'mon!",
    "Remember the Time!",
    "Keep the faith!",
    "You know it!",
    "Hoo!",
    "Aaow!",
    "That's right!",
    "L.O.V.E.",
    "Yall should do smth fun.",
    "She told my baby",
    "Im bored..."
]


intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

    if not daily_mj.is_running():
        daily_mj.start()


async def join_voice(channel_id):
    channel = bot.get_channel(channel_id)

    if channel and isinstance(channel, discord.VoiceChannel):
        try:
            vc = await channel.connect()

            print("Joined voice channel")

            await asyncio.sleep(3600)  # 1 hour

            await vc.disconnect()

            print("Left voice channel")

        except Exception as e:
            print("Voice error:", e)


@tasks.loop(hours=24)
async def daily_mj():

    # Send messages
    channels = [
        bot.get_channel(TEXT_CHANNEL_1),
        bot.get_channel(TEXT_CHANNEL_2)
    ]

    for channel in channels:
        if channel:
            await channel.send(random.choice(LINES))


    # Join voice once a day
    voice_channels = [
        VOICE_CHANNEL_1,
        VOICE_CHANNEL_2
    ]

    await join_voice(random.choice(voice_channels))


@bot.command()
async def hehe(ctx):
    await ctx.send("HEHE 🕺")


bot.run(os.getenv("TOKEN"))