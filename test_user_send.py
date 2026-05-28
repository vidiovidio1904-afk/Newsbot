"""Тест отправки сообщения пользователю"""
import asyncio
import os
from dotenv import load_dotenv
from telegram import Bot

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
USER_ID = 1555620234  # Ваш ID

async def test():
    bot = Bot(token=BOT_TOKEN)
    
    try:
        # Отправляем тестовое сообщение вам
        await bot.send_message(
            chat_id=USER_ID,
            text="✅ Бот работает! Тестовое сообщение от @News_gt_bot",
        )
        print("[OK] Сообщение отправлено вам в Telegram!")
        print("Проверьте личные сообщения от @News_gt_bot")
    except Exception as e:
        print(f"[ERROR] {e}")
        print("Сначала нажмите Start в @News_gt_bot")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
