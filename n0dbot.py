import discord
from discord.ext import commands
from discord import app_commands
from n0d import N0D

class AddEntry(discord.ui.Modal, title='Add Entry'): 
    name = discord.ui.TextInput(
        label = 'Name',
        placeholder = 'New entry',
        required = True
    )
    desc = discord.ui.TextInput(
        label = 'Description', 
        placeholder = 'Description of new entry.',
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
    async def list_entries(
        self, 
        interaction:discord.Interaction, 
        perm: str | None = "Owner"
    ) -> None:
        n0d = N0D(interaction.user.id)
        await interaction.response.send_message(str(n0d.listEntriesByPerm(perm)))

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