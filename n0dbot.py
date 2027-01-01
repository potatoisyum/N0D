import discord
from discord.ext import commands
from discord import app_commands
from n0d import N0D

class EntryView(discord.ui.View): 
    def __init__(self, name: str, desc: str | None, source: int | None = None):
        super().__init__(timeout=300)
        self.name = name
        self.desc = desc
        self.source = source
        self.data : dict[str,str] = {}

    def create_embed(self) -> discord.Embed:
        embed = discord.Embed(
            title = self.name,
            description = self.desc or "No description"
        )
        embed.add_field(name="Source", value=str(self.source), inline=False)
        embed.add_field(name="Data", value=str(self.data), inline=False)
        return embed

    @discord.ui.button(label="Add Entry")
    async def add(self, interaction: discord.Interaction, button: discord.ui.Button):
        n0d = N0D(interaction.user.id)
        try:
            n0d.createEntry(
                name = self.name,
                source = self.source,
                desc = self.desc,
                data = self.data
            )
            embed = self.create_embed()
            embed.set_footer(text = "Entry Added")
            await interaction.response.edit_message(embed = embed, view = None)
        except:
            raise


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
        source: int | None = None
    ) -> None: 
        view = EntryView(name, desc, source)
        await interaction.response.send_message(
            embed=view.create_embed(),
            view=view,
            ephemeral=True
        )

    @entry.command(name = "list", description = "Lists all of your entries.")
    async def list_entries(
        self, 
        interaction:discord.Interaction, 
        perm: str | None = "Owner"
    ) -> None:
        n0d = N0D(interaction.user.id)
        await interaction.response.send_message(str(n0d.listEntriesByPerm(perm)))

    write = app_commands.Group(name="write", description="Writing related commands.")

    @write.command(name="book", description="Add a book project")
    async def add_book(self, interaction: discord.Interaction) -> None:
        await interaction.response.send_message("Book added")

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