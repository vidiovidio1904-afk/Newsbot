"""Тест канала NewsRostovnadon"""
import asyncio
from telegram import Bot
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def test():
    bot = Bot(token=BOT_TOKEN)
    
    username = "@NewsRostovnadon"
    print(f"Проверяем: {username}")
    
    try:
        chat = await bot.get_chat(username)
        print(f"[OK] Канал: {chat.title}")
        print(f"ID: {chat.id}")
        print(f"Username: {chat.username}")
        
        # Отправляем сообщение
        await bot.send_message(
            chat_id=chat.id,
            text="🤖 Тест от новостного бота!",
        )
        print("\n[OK] Сообщение отправлено!")
        
        # Сохраняем ID
        with open(".env", "w", encoding="utf-8") as f:
            f.write(f"BOT_TOKEN={BOT_TOKEN}\n")
            f.write(f"CHANNEL_ID={chat.id}\n")
        print(f"ID сохранён: {chat.id}")
        
    except Exception as e:
        print(f"[ERROR] {e}")
        print("\nВозможные причины:")
        print("1. Канала не существует")
        print("2. Канал приватный (не публичный)")
        print("3. Бот @News_gt_bot не добавлен в канал")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
