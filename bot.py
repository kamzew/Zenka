import discord
import os
from dotenv import load_dotenv
from discord.ext import commands
load_dotenv()

print("Lancement du bot...")
bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Bot allumé !")
    #syncroniser les commandes
    try:
        #sync
        synced = await bot.tree.sync()
        print(f"Commandes slash syncronysées : {len(synced)}")
    except Exception as e:
        print(e)

# Commande bienvenue
@bot.event
async def on_message(message: discord.Message):
    if message.content == 'bonjour':
        channel = message.channel
        author = message.author
        await author.send("Comment tu vas ?")
    if message.content == 'bienvenue':
        welcome_channel = bot.get_channel(1502008697381978284)
        await welcome_channel.send("Bienvenue sur le serveur !")

@bot.tree.command(name="test", description="Tester les embeds")
async def test(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Test Title",
        description="Description de l'embed",
        color=discord.Color.red()
    )
    embed.add_field(name="Hacking", value="Apprendre le hacking en s'amusant !", inline=False)
    embed.add_field(name="OSINT", value="Apprendre a retrouver n'importe qui en s'amusant !", inline=False)
    embed.set_footer(text="On essaye de creer un bot comme on peu")
    embed.set_image(url="https://cdn.discordapp.com/attachments/1502008697381978284/1502024327611027616/BANNIERE_DISCORD.png?ex=69fe34a9&is=69fce329&hm=c55c2e512cbfad8b4ae27c1a3122df6185b61ffca48eeaa45d20c18995865f4a&")

    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="warn", description="Alerter une personne")
async def warn(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message("Alerte envoyé !")
    await member.send("Tu as reçu une alerte.")

@bot.tree.command(name="ban", description="Alerter une personne")
async def ban(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message("Ban envoyé !")
    await member.ban(reason="Tu n'es pas abonné")
    await member.send("Tu as été banni.")

# Commande youtube
@bot.tree.command(name="youtube", description="Affiche ma chaine youtube")
async def youtube(interation: discord.Interaction):
    await interation.response.send_message("Voici le lien de ma chaine : https://www.youtube.com/@kamzew")



bot.run(os.getenv('DISCORD_TOKEN'))

