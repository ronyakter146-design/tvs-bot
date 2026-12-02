import os
import discord
from discord.ext import commands

# টোকেনটি Pella-এর Environment Variables থেকে নেবে
TOKEN = os.getenv("DISCORD_TOKEN") 

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# আপনার ওয়েলকাম চ্যানেলের আইডি
WELCOME_CHANNEL_ID = 1577292988697153587

# আপনার দেওয়া সুন্দর ওয়েলকাম মেসেজ
WELCOME_TEXT = (
    "🎉 Welcome {mention} to **The Vortex Squad** 🎉\n\n"
    "We're glad to have you here. ❤️\n\n"
    "Check these channels to get started:\n\n"
    "📜 <#1576839854791065721> — Server rules\n"
    "📢 <#1576839919341408267> — Important updates\n"
    "💬 <#1576840197931536414> — Chat with everyone\n\n"
    "Use `/genimg`, `/genimgalt` or `/genvid` from **TVS Generator** in <#1576840300872073226>!\n\n"
    "Hope you enjoy your stay. Have fun and be kind! ✨"
)

@bot.event
async def on_ready():
    print(f"✅ লগইন সফল! বট এখন অনলাইন: {bot.user}")

@bot.event
async def on_member_join(member):
    # বট নিজে জয়েন করলে যেন মেসেজ না দেয়
    if member.bot:
        return
        
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel:
        # Embed (সুন্দর বক্স) তৈরি করা হচ্ছে
        embed = discord.Embed(
            description=WELCOME_TEXT.format(mention=member.mention),
            color=discord.Color.from_rgb(255, 182, 193)  # soft pink কালার
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        
        # মেসেজটি পাঠানো হচ্ছে
        await channel.send(embed=embed)
    else:
        print("চ্যানেল খুঁজে পাওয়া যায়নি! ID ঠিক আছে কিনা চেক করুন।")

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 বট ২৪/৭ অনলাইন আছে!")

# টোকেন চেক এবং বট চালু
if TOKEN is None:
    print("ERROR: DISCORD_TOKEN পাওয়া যায়নি! Pella-এর Environment ট্যাব চেক করুন।")
else:
    bot.run(TOKEN)