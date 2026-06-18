import discord
from discord.ext import commands
import logging
from intent_classifier import IntentClassifier
from response_handler import ResponseHandler
from config import Config

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=Config.PREFIX, intents=intents)
classifier = IntentClassifier()
responder = ResponseHandler()


@bot.event
async def on_ready():
    logger.info(f"Bot online as {bot.user}")
    await bot.change_presence(activity=discord.Game(name="Helping you out!"))


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    try:
        intent, confidence = classifier.predict(message.content)
        logger.info(f"User: '{message.content}' | Intent: {intent} | Confidence: {confidence:.2f}")

        response = responder.get_response(intent, confidence)
        await message.channel.send(response)

    except Exception as e:
        logger.error(f"Error handling message: {e}")
        await message.channel.send("Sorry, something went wrong. Please try again.")

    await bot.process_commands(message)


@bot.command(name="ping")
async def ping(ctx):
    """Check bot latency."""
    await ctx.send(f"Pong! Latency: {round(bot.latency * 1000)}ms")


@bot.command(name="help_me")
async def help_me(ctx):
    """Display available commands."""
    embed = discord.Embed(title="Bot Commands", color=discord.Color.blue())
    embed.add_field(name="!ping", value="Check bot latency", inline=False)
    embed.add_field(name="!help_me", value="Show this help message", inline=False)
    embed.add_field(name="Just chat!", value="Send any message and I'll respond intelligently.", inline=False)
    await ctx.send(embed=embed)


if __name__ == "__main__":
    bot.run(Config.TOKEN)
