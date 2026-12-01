import discord
from discord.ext import commands
import os
import random

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# DarwinAI Roast Generator - 4200+ combos
openers = ["Bro", "Nah cuz", "Listen", "Be honest", "No lie", "My guy", "Fam", "Dawg", "Yo", "Awe", "Eh", "Bruh", "My G", "Chief", "Boss"]
middles = [
    "you built like", "you look like", "you got the energy of", "you move like",
    "your face is giving", "your aura is", "your game is", "your drip is",
    "your brain is running on", "your personality is like", "you talk like",
    "you walk like", "your rizz is like", "your style is", "your vibe is",
    "your confidence is like", "your comebacks are like", "your life is like"
]
ends = [
    "a default skin with no V-Bucks", "a Terms & Conditions page", "a loading screen that never loads",
    "a potato charging a phone", "Eskom during load shedding", "a WhatsApp status nobody views",
    "a brick wall with no rizz", "a group project ghost", "a keyboard full of L's",
    "a face card that got declined", "a 2% battery with no charger", "a drought in Limpopo",
    "a snail asking for directions", "a bot that keeps losing", "a mirror losing at rock paper scissors",
    "Google Maps arguing back", "a pop quiz on a Friday", "a teacher's favourite with no friends",
    "a screen time report with no life", "a funeral for dead jokes", "a WiFi signal from 3 streets away",
    "a declined card at KFC", "a taxi that never comes", "a SASSA queue on Monday",
    "a load shedding schedule", "a phone with no storage", "a password you always forget",
    "a school bell that rings too early", "a dataless WhatsApp call", "a broken earphone with one side working",
    "a 2010 meme that died", "a Capri-Sun with no straw", "a soccer ball with no air",
    "a TV with no remote", "a school lunchbox with no food", "a cracked phone screen",
    "a charger that only works at one angle", "a taxi rank at 5pm", "a Monday morning assembly",
    "a maths test you didn't study for", "a group chat where everyone left you on read",
    "a TikTok with 0 views", "a YouTube ad you can't skip", "a game that keeps crashing",
    "a KFC bucket with only bones", "a shower with only cold water", "a bed with no blanket in winter",
    "a joke your uncle tells every braai", "a braai with no meat", "a party with no music"
]

def get_roast():
    return f"{random.choice(openers)} {random.choice(middles)} {random.choice(ends)}"

# Classic one-liners for extra spice
classic_roasts = [
    "Your face card got declined",
    "Bro you so slow, you got lapped by a loading bar",
    "You got more L's than a keyboard",
    "Your aura is -1000, even ghosts avoid you",
    "Bro you so dry, the Sahara is taking notes",
    "Your IQ is lower than your screen time",
    "You look like you argue with Google Maps",
    "Bro you so unlucky, you lose at rock paper scissors against a mirror",
    "Even ChatGPT would say 'I can't help with that' to you",
    "You got the rizz of a brick wall",
]

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)

@bot.tree.command(name="roast", description="Roast someone - 4000+ roasts")
async def roast(interaction: discord.Interaction, user: discord.Member = None):
    target = user.mention if user else interaction.user.mention
    if random.random() < 0.2:
        roast_text = random.choice(classic_roasts)
    else:
        roast_text = get_roast()
    await interaction.response.send_message(f"{target} {roast_text}")

@bot.tree.command(name="ping", description="Check if DarwinAI is alive")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("DarwinAI is ONLINE mf! 🔥")

@bot.tree.command(name="roastbattle", description="Roast battle between 2 people")
async def roastbattle(interaction: discord.Interaction, user1: discord.Member, user2: discord.Member):
    winner = random.choice([user1, user2])
    await interaction.response.send_message(f"🥊 ROAST BATTLE: {user1.mention} vs {user2.mention}\n\nWinner: {winner.mention} - {get_roast()}")

bot.run(os.getenv("MTU3NzQwMTQxOTk5OTIxNTgwOA.G2DPaZ.-XnQuKjWHCMC9NshoEnw0V-4c4S0sKjZHOlYPQ"))
