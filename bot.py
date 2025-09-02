import logging
from aiogram import Bot, Dispatcher, types, executor
from config import API_TOKEN
from modules import moderation, anime

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Register modules
moderation.register_handlers(dp)
anime.register_handlers(dp)

@dp.message_handler(commands=["start"])
async def cmd_start(message: types.Message):
    await message.reply("Hello! I'm a Nancy‑style bot. Use /help to see what I can do.")

@dp.message_handler(commands=["help"])
async def cmd_help(message: types.Message):
    help_text = (
        "/start - Start the bot\n"
        "/help - Show this help\n"
        "\n"
        "Moderation:\n"
        "  /ban <user> - Ban a user (admin only)\n"
        "  /welcome - Set welcome message (admin only)\n"
        "\n"
        "Anime:\n"
        "  /anime <name> - Get anime info\n    "
    )
    await message.reply(help_text)

if name == "main":
    executor.start_polling(dp, skip_updates=True)