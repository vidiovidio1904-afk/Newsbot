"""Отправка тестовой новости"""
import asyncio
import os
from dotenv import load_dotenv
from telegram import Bot

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

async def test():
    bot = Bot(token=BOT_TOKEN)
    
    # Тестовая новость с фото
    photo_url = "https://news161.ru/wp-content/uploads/2026/03/zagruzhennoe.jpg"
    
    caption = """📰 **ТЕСТОВАЯ НОВОСТЬ**

📌 Источник: News Bot Test
🕒 Время: Сейчас

Это тестовое сообщение от новостного бота.

Если вы видите это сообщение с фото - бот работает правильно! ✅

🔗 [Канал новостей](https://t.me/NewsRostovnadon)"""

    try:
        await bot.send_photo(
            chat_id=CHANNEL_ID,
            photo=photo_url,
            caption=caption,
            parse_mode="Markdown",
        )
        print("[OK] Тестовая новость отправлена!")
        print("Проверьте канал @NewsRostovnadon")
    except Exception as e:
        print(f"[ERROR] {e}")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
