from aiogram import types, Dispatcher
from config import ADMIN_IDS, WELCOME_MESSAGE

async def cmd_ban(message: types.Message):
    if message.from_user.id not in ADMIN_IDS:
        return await message.reply("You’re not authorized to use /ban.")
    if not message.reply_to_message:
        return await message.reply("Reply to a user to ban them.")
    await message.bot.kick_chat_member(message.chat.id, message.reply_to_message.from_user.id)
    await message.reply(f"Banned {message.reply_to_message.from_user.full_name}")

async def cmd_welcome(message: types.Message):
    if message.from_user.id not in ADMIN_IDS:
        return await message.reply("You’re not authorized to use /welcome.")
    args = message.get_args()
    if args:
        mod = import("config").WELCOME_MESSAGE  # simple config override; better via DB
        import("config").WELCOME_MESSAGE = args
        return await message.reply(f"Welcome message set to:\n{args}")
    await message.reply("Usage: /welcome <your welcome text>")

async def on_user_joined(message: types.Message):
    if message.new_chat_members:
        for user in message.new_chat_members:
            await message.reply(f"{user.full_name}, {WELCOME_MESSAGE}")

def register_handlers(dp: Dispatcher):
    dp.register_message_handler(cmd_ban, commands=["ban"], commands_prefix="/")
    dp.register_message_handler(cmd_welcome, commands=["welcome"], commands_prefix="/")
    dp.register_message_handler(on_user_joined, content_types=types.ContentTypes.NEW_CHAT_MEMBERS)