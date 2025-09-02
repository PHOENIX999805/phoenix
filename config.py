import os
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv("TELEGRAM_API_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", 0))
ADMIN_IDS = list(map(int, os.getenv("ADMIN_IDS", "").split(","))) if os.getenv("ADMIN_IDS") else []
WELCOME_MESSAGE = os.getenv("WELCOME_MESSAGE", "Welcome to the group!")