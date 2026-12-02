import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, InlineQuery, InlineQueryResultArticle, InputTextMessageContent
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config import BOT_TOKEN, ADMIN_IDS, WEB_RESULTS, INLINE_RESULTS
from search import universal_search
from database import init_db, save_search, get_stats
from keyboards import main_keyboard, category_keyboard
from keepalive import start_keepalive

logging.basicConfig(level=logging.INFO)
bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🔎 <b>Universal Finder</b>\n\nBusca información en Internet, vídeos, imágenes y más.\n"
        "Escribe una consulta o elige una categoría.",
        reply_markup=main_keyboard()
    )

@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer(
        "<b>Comandos</b>\n/start — menú principal\n/search consulta — búsqueda universal\n"
        "/web consulta — búsqueda web\n/video consulta — vídeos\n/image consulta — imágenes\n"
        "/music consulta — música\n/cancel — cancelar (en búsquedas interactivas)\n"
        "También puedes usar @tu_bot consulta en cualquier chat."
    )

async def run_search(message: Message, query: str, category: str = "all"):
    query = query.strip()
    if not query:
        await message.answer("Escribe qué quieres buscar. Ejemplo: <code>/search películas de acción</code>")
        return
    status = await message.answer("🔍 Buscando resultados…")
    try:
        results = await universal_search(query, category)
        await save_search(message.from_user.id, query, category, len(results))
        if not results:
            await status.edit_text("No encontré resultados. Prueba otra consulta.")
            return
        builder = InlineKeyboardBuilder()
        text = f"🔎 <b>Resultados para:</b> {query}\n\n"
        for i, item in enumerate(results[:WEB_RESULTS], 1):
            title = item.get("title", "Resultado")[:180]
            url = item.get("url", "")
            snippet = item.get("snippet", "")[:240]
            text += f"<b>{i}. <a href=\"{url}\">{title}</a></b>\n{snippet}\n\n"
        builder.button(text="🌐 Buscar más en la web", url=f"https://www.google.com/search?q={query.replace(' ', '+')}")
        builder.button(text="🔁 Nueva búsqueda", callback_data="new_search")
        builder.adjust(1)
        await status.edit_text(text[:4000], reply_markup=builder.as_markup(), disable_web_page_preview=True)
    except Exception:
        logging.exception("Search failed")
        await status.edit_text("⚠️ La búsqueda falló. Comprueba la conexión o intenta otra consulta.")

@dp.message(Command("search"))
async def search_cmd(message: Message):
    await run_search(message, message.text.partition(" ")[2], "all")

@dp.message(Command("web"))
async def web_cmd(message: Message):
    await run_search(message, message.text.partition(" ")[2], "web")

@dp.message(Command("video"))
async def video_cmd(message: Message):
    await run_search(message, message.text.partition(" ")[2], "video")

@dp.message(Command("image"))
async def image_cmd(message: Message):
    await run_search(message, message.text.partition(" ")[2], "image")

@dp.message(Command("music"))
async def music_cmd(message: Message):
    await run_search(message, message.text.partition(" ")[2], "music")

@dp.message(Command("stats"))
async def stats_cmd(message: Message):
    if message.from_user.id not in ADMIN_IDS:
        return
    stats = await get_stats()
    await message.answer(f"📊 <b>Estadísticas</b>\nBúsquedas: {stats['searches']}\nUsuarios: {stats['users']}")

@dp.callback_query(lambda c: c.data == "new_search")
async def new_search_cb(callback):
    await callback.message.answer("Envía una consulta con /search, /web, /video, /image o /music.")
    await callback.answer()

@dp.message()
async def text_search(message: Message):
    if message.text and not message.text.startswith("/"):
        await run_search(message, message.text, "all")

@dp.inline_query()
async def inline_search(query: InlineQuery):
    text = query.query.strip()
    if not text:
        await query.answer([], cache_time=2, is_personal=True)
        return
    try:
        results = await universal_search(text, "all")
        articles = []
        for n, item in enumerate(results[:INLINE_RESULTS]):
            title = item.get("title", "Resultado")[:100]
            url = item.get("url", "")
            snippet = item.get("snippet", "")[:250]
            articles.append(InlineQueryResultArticle(
                id=str(n), title=title,
                description=snippet,
                input_message_content=InputTextMessageContent(
                    message_text=f"<a href=\"{url}\">{title}</a>\n{snippet}",
                    parse_mode=ParseMode.HTML
                )
            ))
        await query.answer(articles, cache_time=15, is_personal=True)
    except Exception:
        await query.answer([], cache_time=2, is_personal=True)

async def main():
    await init_db()
    start_keepalive()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
