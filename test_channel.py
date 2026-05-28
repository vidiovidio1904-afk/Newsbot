"""Тест публикации новостей в канал"""
import asyncio
import logging
import sys
sys.stdout.reconfigure(encoding='utf-8')

from telegram import Bot
from config import BOT_TOKEN, CHANNEL_ID
from parser import NewsParser

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    encoding='utf-8',
)
logger = logging.getLogger(__name__)


async def test_publish():
    """Тест публикации в канал"""
    print(f"Token: {BOT_TOKEN[:20]}...")
    print(f"Channel ID: {CHANNEL_ID}")
    
    # Проверяем токен
    bot = Bot(token=BOT_TOKEN)
    try:
        me = await bot.get_me()
        print(f"[OK] Bot authorized: @{me.username}")
    except Exception as e:
        print(f"[ERROR] Auth error: {e}")
        return
    
    # Проверяем доступ к каналу
    try:
        chat = await bot.get_chat(CHANNEL_ID)
        print(f"[OK] Channel access: {chat.title}")
    except Exception as e:
        print(f"[ERROR] No channel access: {e}")
        print("[INFO] Make sure bot is added to channel as admin")
        return
    
    # Парсим новости
    parser = NewsParser()
    news_list = parser.parse_feeds()
    
    if not news_list:
        print("[INFO] No new news")
        # Отправляем тестовое сообщение
        test_message = "[BOT TEST] Bot is working correctly!"
        try:
            await bot.send_message(
                chat_id=CHANNEL_ID,
                text=test_message,
            )
            print("[OK] Test message sent")
        except Exception as e:
            print(f"[ERROR] Send error: {e}")
        return
    
    print(f"[INFO] Found {len(news_list)} new news")
    
    # Публикуем первую новость
    news = news_list[0]
    message = (
        f"**{news['title']}**\n\n"
        f"Source: {news['source']}\n"
        f"Published: {news['published']}\n\n"
        f"{news['summary']}\n\n"
        f"[Read more]({news['link']})"
    )
    
    try:
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=message,
            parse_mode="Markdown",
            disable_web_page_preview=True,
        )
        print("[OK] News published to channel!")
    except Exception as e:
        print(f"[ERROR] Publish error: {e}")
    
    await bot.close()


if __name__ == "__main__":
    asyncio.run(test_publish())
