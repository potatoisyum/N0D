import discord
from discord.ext import commands
from discord import app_commands
import typing
import n0dDb

db_path = "n0d.db"
db = n0dDb.Db(db_path)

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

    effort = app_commands.Group(name = "effort", description = "Manage efforts.")

    @effort.command(name = "add", description = "Add effort.") 
    async def add_effort(self, interaction:discord.Interaction) -> None: 
        
        await interaction.response.send_message("WIP add")

    @effort.command(name = "list", description = "Lists all of your efforts.")
    async def list_efforts(self,interaction:discord.Interaction) -> None:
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