from aiogram import types, Dispatcher
import aiohttp

ANILIST_SEARCH_URL = "https://api.jikan.moe/v4/anime"

async def cmd_anime(message: types.Message):
    query = message.get_args()
    if not query:
        return await message.reply("Usage: /anime <anime name>")
    await message.reply("Searching for anime...")
    async with aiohttp.ClientSession() as session:
        params = {"q": query, "limit": 1}
        async with session.get(ANILIST_SEARCH_URL, params=params) as resp:
            data = await resp.json()
    results = data.get("data")
    if not results:
        return await message.reply("No results found.")
    anime = results[0]
    title = anime.get("title")
    url = anime.get("url")
    synopsis = anime.get("synopsis", "No synopsis available.")[:500]
    msg = f"{title}\n{synopsis}...\n[More info]({url})"
    await message.reply(msg, parse_mode="Markdown")

def register_handlers(dp: Dispatcher):
    dp.register_message_handler(cmd_anime, commands=["anime"], commands_prefix="/")