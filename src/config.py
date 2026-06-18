import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    TOKEN: str = os.getenv("DISCORD_TOKEN", "")
    PREFIX: str = os.getenv("BOT_PREFIX", "!")

    if not TOKEN:
        raise ValueError("DISCORD_TOKEN not set in .env file")
