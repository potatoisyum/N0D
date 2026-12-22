import discord
from discord.ext import commands
from discord import app_commands
from n0d import *

class AddEffort(discord.ui.Modal, title='Add Effort'): 
    name = discord.ui.TextInput(
        label = 'Name',
        placeholder = 'New effort', 
        required = True
    )
    desc = discord.ui.TextInput(
        label = 'Description', 
        placeholder = 'Description of new effort.', 
        style = discord.TextStyle.paragraph, 
        required = True
    )

class N0DGroup(app_commands.Group, name="nod"): 
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        super().__init__()

    @app_commands.command(name="ping", description="...")
    async def _ping(self, interaction: discord.Interaction) -> None:
        await interaction.response.send_message("pong!")

    # user = app_commands.Group(name="user")

    entry = app_commands.Group(name = "entry", description = "Manage entries.")

    @entry.command(name = "add", description = "Add entry.") 
    async def add_entry(
        self, 
        interaction:discord.Interaction, 
        name: str, 
        desc: str | None = None, 
        source: int | None = None, 
        perms: str | None = None, 
        data: str | None = None
    ) -> None: 
        await interaction.response.send_message(f"WIP add name:{name}, desc:{desc}, source:{source}, perm:{perms}, data:{data}")

    @entry.command(name = "list", description = "Lists all of your entries.")
    async def list_entries(self, interaction:discord.Interaction) -> None:
        await interaction.response.send_message("WIP list")

class N0DBot(commands.Bot): 
    def __init__(self) -> None:
        super().__init__(command_prefix='!', intents=discord.Intents.default())

    async def setup_hook(self) -> None: 
        bot.tree.add_command(N0DGroup(self))
        self.tree.copy_global_to(guild=discord.Object(id=605139144313667584))
        await self.tree.sync()
        print('Complete')

bot = N0DBot()

try:
    with open("secret.txt", "r") as secret:
        bot.run(secret.read()) 
except: 
    print("secret.txt not found")