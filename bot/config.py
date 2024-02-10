import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ACCEPTED_USERS = os.getenv("ACCEPTED_USERS")
