import discord
from discord.ext import commands
from discord.ui import Button, View, Modal, TextInput
import os
import json
from dotenv import load_dotenv
from deadlock_api import DeadlockAPI

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# File to store Steam IDs
STEAM_IDS_FILE = 'steam_ids.json'

def load_steam_ids():
    if os.path.exists(STEAM_IDS_FILE):
        with open(STEAM_IDS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_steam_ids(data):
    with open(STEAM_IDS_FILE, 'w') as f:
        json.dump(data, f, indent=2)

steam_ids = load_steam_ids()

class ConnectModal(Modal, title="Connect your Steam ID"):
    steam_id = TextInput(
        label="Steam ID",
        placeholder="Enter your Steam ID (e.g., 76561198245007536)...",
        required=True,
        max_length=100
    )
    
    steam_username = TextInput(
        label="Steam Username",
        placeholder="Enter your Steam username...",
        required=True,
        max_length=100
    )
    
    async def on_submit(self, interaction: discord.Interaction):
        discord_username = str(interaction.user.name)
        
        # Store as nested dictionary
        steam_ids[discord_username] = {
            "steam_id": self.steam_id.value,
            "steam_username": self.steam_username.value
        }
        save_steam_ids(steam_ids)
        
        await interaction.response.send_message(
            f"✅ Linked!\n"
            f"Discord: {discord_username}\n"
            f"Steam ID: `{self.steam_id.value}`\n"
            f"Steam Username: {self.steam_username.value}",
            ephemeral=True
        )

class ConnectView(View):
    @discord.ui.button(label="Connect Steam ID", style=discord.ButtonStyle.primary)
    async def connect_button(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_modal(ConnectModal())

@bot.command()
async def setup(ctx):
    if ctx.author.name not in steam_ids:
        view = ConnectView()
        await ctx.send("**Link your Steam ID for Deadlock stats**\nClick below:", view=view)
    else:
        await ctx.send("You've already connected your Steam ID! Run the !help command to see all available commands")

@bot.command()
async def matches(ctx):
    username = str(ctx.author.name)
    
    if username not in steam_ids:
        await ctx.send("❌ You haven't linked your Steam ID yet! Use `!setup` first.")
        return

@bot.command()
async def getSteamData(ctx):
    api = DeadlockAPI()

    username = api.get_steam_username(steam_ids[ctx.author.name]["steam_id"], steam_ids[ctx.author.name]["steam_username"])

    print(f"Steam username: {username}")


@bot.event
async def on_ready():
    print(f'✓ Bot is online! Logged in as {bot.user}')

bot.run(TOKEN)