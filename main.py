import logging,asyncio
from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import Application,CommandHandler,ContextTypes
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from config import BOT_TOKEN,CHANNEL_ID,CHECK_INTERVAL,USE_AI,USE_OLLAMA,USE_GIGACHAT,OLLAMA_MODEL
from parser import NewsParser
logging.basicConfig(format="%(asctime)s-%(name)s-%(levelname)s-%(message)s",level=logging.INFO)
logger=logging.getLogger(__name__)
news_parser=NewsParser()
app=None
async def start_command(update:Update,context:ContextTypes.DEFAULT_TYPE):
    keyboard=InlineKeyboardMarkup([[InlineKeyboardButton("📢Подписаться",url="https://t.me/NewsRostovnadon")]])
    ai_status="✅AI(Ollama)" if USE_OLLAMA else("✅AI(GigaChat)" if USE_GIGACHAT else"❌AI выключен")
    await update.message.reply_text(f"👋Бот новостей Ростова.\n📰Новости каждый час.\n🤖{ai_status}\n📢@NewsRostovnadon\n/start /latest /stats /help",reply_markup=keyboard,parse_mode="Markdown")
async def latest_command(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔍Ищу новости...")
    news_list=news_parser.parse_feeds()
    if not news_list:await update.message.reply_text("📭Новостей нет.");return
    for news in news_list[:3]:
        cats=" | ".join(news.get('categories',[]))+"\n\n" if news.get('categories')else""
        tags=" ".join(news.get('hashtags',['#новости']))
        msg=f"📰**{news['title']}**\n\n{cats}{news['summary']}\n\n━━━━━━━━\n🕒{news['published'][:16]}\n📌{news['source']}\n{tags}\n🔗{news['link']}"
        try:
            if news.get("image"):await update.message.reply_photo(photo=news["image"],caption=msg,parse_mode="Markdown")
            else:await update.message.reply_text(msg,parse_mode="Markdown")
        except Exception as e:logger.error(f"Ошибка:{e}")
async def stats_command(update:Update,context:ContextTypes.DEFAULT_TYPE):
    stats=news_parser.get_statistics()
    ai=f"✅{stats.get('ai_type')}" if stats.get('ai_enabled')else"❌Выключен"
    await update.message.reply_text(f"📊Новостей:{stats['total_stored']}\nИсточников:{stats['sources']}\nAI:{ai}\n\nИнтервал:{CHECK_INTERVAL//60}мин")
async def help_command(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ℹ️/start старт\n/latest новости\n/stats статистика\n/post публикация")
async def publish_news():
    logger.info("===Проверка новостей===")
    try:news_list=news_parser.parse_feeds()
    except Exception as e:logger.error(f"Ошибка парсинга:{e}");return
    if not news_list:logger.info("Новостей нет");return
    logger.info(f"Найдено{len(news_list)}новостей")
    if not CHANNEL_ID or not app:logger.error("CHANNEL_ID или app не настроен");return
    published=0
    for news in news_list:
        try:
            cats=" | ".join(news.get('categories',[]))+"\n\n" if news.get('categories')else""
            tags=" ".join(news.get('hashtags',[]))
            caption=f"📰**{news['title']}**\n📌{news['source']}"
            if news.get('categories'):caption+=f" | {', '.join(news['categories'])}"
            if news.get("image"):
                await app.bot.send_photo(chat_id=CHANNEL_ID,photo=news["image"],caption=caption,parse_mode="Markdown")
                full_msg=f"{cats}{news['summary']}\n\n━━━━━━━━\n🕒{news['published'][:16]}\n{tags}\n🔗{news['link']}"
                await app.bot.send_message(chat_id=CHANNEL_ID,text=full_msg,parse_mode="Markdown",disable_web_page_preview=True)
            else:
                msg=f"📰**{news['title']}**\n\n{cats}{news['summary']}\n\n━━━━━━━━\n🕒{news['published'][:16]}\n📌{news['source']}\n{tags}\n🔗{news['link']}"
                await app.bot.send_message(chat_id=CHANNEL_ID,text=msg,parse_mode="Markdown",disable_web_page_preview=True)
            published+=1;logger.info(f"Опубликовано:{news['title'][:40]}...");await asyncio.sleep(2)
        except Exception as e:logger.error(f"Ошибка публикации:{e}");await asyncio.sleep(5)
    logger.info(f"===Готово:{published}/{len(news_list)}===")
async def post_news_command(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔄Публикую...");await publish_news();await update.message.reply_text("✅")
def main():
    global app
    if not BOT_TOKEN:logger.error("BOT_TOKEN не найден!");return
    if USE_OLLAMA:logger.info(f"✅AI:Ollama({OLLAMA_MODEL})")
    elif USE_GIGACHAT:logger.info("✅AI:GigaChat")
    else:logger.info("❌AI выключен")
    app=Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start",start_command))
    app.add_handler(CommandHandler("latest",latest_command))
    app.add_handler(CommandHandler("stats",stats_command))
    app.add_handler(CommandHandler("help",help_command))
    app.add_handler(CommandHandler("post",post_news_command))
    scheduler=AsyncIOScheduler()
    scheduler.add_job(publish_news,trigger=IntervalTrigger(seconds=CHECK_INTERVAL),id="news_publisher",replace_existing=True)
    scheduler.start()
    logger.info(f"Бот запущен! Интервал:{CHECK_INTERVAL//60}мин,Канал:{CHANNEL_ID}")
    app.run_polling(allowed_updates=Update.ALL_TYPES)
if __name__=="__main__":main()
