"""Тест - поиск канала по username"""
import asyncio
import os
from dotenv import load_dotenv
from telegram import Bot

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def test():
    bot = Bot(token=BOT_TOKEN)
    
    # Пробуем разные варианты username канала
    variants = [
        "@newsrostovvnadon",
        "@NEWSROSTOVVNADON",
        "newsrostovvnadon",
        "NEWSROSTOVVNADON",
        "t.me/newsrostovvnadon",
    ]
    
    for username in variants:
        try:
            chat = await bot.get_chat(username)
            print(f"[OK] Канал найден: {chat.title}")
            print(f"ID: {chat.id}")
            print(f"Username: {chat.username}")
            print(f"Type: {chat.type}")
            
            # Пробуем отправить сообщение
            await bot.send_message(
                chat_id=chat.id,
                text="🤖 Тест от новостного бота!",
            )
            print("\n[OK] Сообщение отправлено в канал!")
            
            # Сохраняем правильный ID
            with open(".env", "w", encoding="utf-8") as f:
                f.write(f"BOT_TOKEN={BOT_TOKEN}\n")
                f.write(f"CHANNEL_ID={chat.id}\n")
            print(f"\n[OK] ID канала сохранён в .env: {chat.id}")
            
            await bot.close()
            return
            
        except Exception as e:
            print(f"[X] {username}: {e}")
    
    print("\nНе удалось найти канал. Проверьте:")
    print("1. Канал существует и публичный")
    print("2. Бот @News_gt_bot добавлен в канал как администратор")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
