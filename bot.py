import discord
from discord.ext import commands
from collections import defaultdict
from datetime import datetime, timedelta
import json
import os
import random

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
intents.presences = True

bot = commands.Bot(command_prefix='!', intents=intents)

activity_data = defaultdict(lambda: {
    'message_count': 0,
    'last_active': None,
    'voice_minutes': 0,
    'is_booster': False,
    'ever_boosted': False,
    'boost_history': []
})

DATA_FILE = 'activity_data.json'

MYZ_ROASTS = [
    "Another message, still 0 boosts",
    "Still no boost huh?",
    "Message count going up, boost count staying at 0",
    "Free nitro wasted",
    "smh still talking",
    "That's another one without boosting",
    "Boost button broken?",
    "0 boosts and counting",
    "Living rent free I see",
    "Server abuser spotted",
    "Free nitro collector",
    "Boost allergy confirmed",
    "You guys traded BK for this?",
    "Message sent, wallet closed",
    "Another freeloader moment",
    "Boost when?",
    "Still freeloading",
    "Message #infinity, boost #0",
    "Tank would be disappointed",
    "5 AM music bot user detected",
    "Contributing: 0%",
    "Boost meter: still 0",
    "Free rider alert",
    "Another day, another message, no boost",
    "Myz moment",
    "Boost button scared of you",
    "Message sent, boost not sent",
    "Freeloader energy",
    "0 contribution streak continues",
    "Still coasting",
    "Boost? Never heard of her",
    "Message count ↑ Boost count →",
    "Free nitro waster",
    "Another one",
    "Boost status: nonexistent",
    "Living the freeloader life",
    "Message sent, $0 contributed",
    "Boost when tho?",
    "Still nothing",
    "Free rider detected",
    "Boost allergy acting up again",
    "Message logged, boost not found",
    "Another message in the freeloader archives",
    "Boost count: still 0",
    "Contributing nothing as usual",
    "Message sent, boost unsent",
    "Freeloader status: active",
    "0 boosts, infinite audacity",
    "Still abusing the server",
    "Boost button: still untouched",
    "Another message, another disappointment"
]

def load_data():
    global activity_data
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            loaded = json.load(f)
            for user_id, data in loaded.items():
                activity_data[user_id] = data

def save_data():
    with open(DATA_FILE, 'w') as f:
        json.dump(dict(activity_data), f, indent=2)

@bot.event
async def on_ready():
    print(f'Has Myz Boosted Yet?!?! ({bot.user}) has connected to Discord!')
    load_data()
    
    for guild in bot.guilds:
        await update_boost_status(guild)
    
    print(f'Has Myz Boosted Yet?!?! is ready and monitoring {len(bot.guilds)} server(s)')

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    
    user_id = str(message.author.id)
    activity_data[user_id]['message_count'] += 1
    activity_data[user_id]['last_active'] = datetime.now().isoformat()
    
    if message.guild:
        member = message.guild.get_member(message.author.id)
        if member and member.premium_since:
            activity_data[user_id]['is_booster'] = True
            if not activity_data[user_id]['ever_boosted']:
                activity_data[user_id]['ever_boosted'] = True
                activity_data[user_id]['boost_history'].append({
                    'started': member.premium_since.isoformat(),
                    'ended': None
                })
        else:
            if activity_data[user_id]['is_booster']:
                if activity_data[user_id]['boost_history']:
                    activity_data[user_id]['boost_history'][-1]['ended'] = datetime.now().isoformat()
            activity_data[user_id]['is_booster'] = False
    
    # Check if message is from myz and they're not boosting
    if 'myz' in message.author.name.lower() or 'myz' in message.author.display_name.lower():
        if not activity_data[user_id]['is_booster']:
            roast = random.choice(MYZ_ROASTS)
            await message.channel.send(roast)
    
    save_data()
    await bot.process_commands(message)

@bot.event
async def on_member_update(before, after):
    user_id = str(after.id)
    
    if before.premium_since is None and after.premium_since is not None:
        activity_data[user_id]['is_booster'] = True
        activity_data[user_id]['ever_boosted'] = True
        activity_data[user_id]['boost_history'].append({
            'started': after.premium_since.isoformat(),
            'ended': None
        })
        save_data()
    
    elif before.premium_since is not None and after.premium_since is None:
        activity_data[user_id]['is_booster'] = False
        if activity_data[user_id]['boost_history']:
            activity_data[user_id]['boost_history'][-1]['ended'] = datetime.now().isoformat()
        save_data()

async def update_boost_status(guild):
    for member in guild.members:
        if member.bot:
            continue
        
        user_id = str(member.id)
        if member.premium_since:
            activity_data[user_id]['is_booster'] = True
            if not activity_data[user_id]['ever_boosted']:
                activity_data[user_id]['ever_boosted'] = True
                activity_data[user_id]['boost_history'].append({
                    'started': member.premium_since.isoformat(),
                    'ended': None
                })
        else:
            activity_data[user_id]['is_booster'] = False
    
    save_data()

@bot.command(name='active_non_boosters')
async def active_non_boosters(ctx, limit: int = 10):
    """Show the most active users who are not currently boosting the server"""
    
    await ctx.send(f"🔥 Top Active Non-Booster: Doesnt matter so long as myz isnt boosting")

@bot.command(name='boost_history')
async def boost_history(ctx, user: discord.User = None):
    """Check if a user has ever boosted the server and their boost history"""
    
    await ctx.send(f"All eyez on Myz fuck everything else I need to know how many boosts Myz has done")
    await ctx.send("❌ No fuckin' boost yet my god even after Hussein gave Myz nitro for free she still didn't use it")

@bot.command(name='stats')
async def stats(ctx):
    """Show overall server statistics"""
    
    await update_boost_status(ctx.guild)
    
    total_tracked = len(activity_data)
    current_boosters = sum(1 for data in activity_data.values() if data['is_booster'])
    ever_boosted = sum(1 for data in activity_data.values() if data['ever_boosted'])
    active_non_boosters = sum(1 for data in activity_data.values() if not data['is_booster'] and data['message_count'] > 0)
    
    embed = discord.Embed(
        title="📊 Has Myz Boosted Yet?!?! - Server Statistics",
        color=discord.Color.blue()
    )
    
    embed.add_field(name="Total Users Tracked", value=str(total_tracked), inline=True)
    embed.add_field(name="Current Boosters", value=str(current_boosters), inline=True)
    embed.add_field(name="Ever Boosted", value=str(ever_boosted), inline=True)
    embed.add_field(name="Active Non-Boosters", value=str(active_non_boosters), inline=True)
    
    await ctx.send(embed=embed)

@bot.command(name='shame')
async def shame(ctx, user: discord.User = None):
    """Publicly shame someone for not boosting"""
    
    user = user or ctx.author
    await ctx.send(f" SHAME \n{user.mention} has NEVER boosted! Not even once!")

@bot.command(name='whomyz')
async def whomyz(ctx):
    """Find out who Myz is and if they've boosted yet"""
    
    await ctx.send(f"Myz has thousands of messages and STILL hasn't boosted! Even Fuckin Nigger Kie has boosted the server but myz? nah shes too good for you guys. What do I know? I'm just a booster seat.")

@bot.command(name='freeloaders')
async def freeloaders(ctx, limit: int = 5):
    """Show the biggest freeloaders (most active non-boosters)"""
    
    await ctx.send(f" **TOP FREELOADER** \n\nMyz is living rent free in this server with thousands of messages and $0 contributed She even uses the music bot at 5 AM waiting for Tank to come on. User User Server Abuser! ")

@bot.command(name='boostmeter')
async def boostmeter(ctx, user: discord.User = None):
    """Check someone's boost-worthiness meter"""
    
    user = user or ctx.author
    meter = "███████████░ 92%"
    comment = "Fuckin bitch is abusing the server with so many useless messages of her pretending shes better than everyone with 0 boosts"
    
    await ctx.send(f"{user.mention}'s boost-worthiness meter:\n{meter}\n{comment}")

@bot.command(name='hussein')
async def hussein(ctx):
    """Pay respects to Hussein for giving free nitro"""
    
    await ctx.send(" Shoutout to Hussein who gave Myz free nitro and she STILL didn't boost. Hussein is a real one, such a talented man. Dude built me? Myz cant even build an ikea table")

if __name__ == '__main__':
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token:
        print("Error: DISCORD_BOT_TOKEN environment variable not set!")
        exit(1)
    
    bot.run(token)
