"""Проверка доступа к каналам бота"""
import asyncio
from telegram import Bot
from config import BOT_TOKEN

async def check_chats():
    bot = Bot(token=BOT_TOKEN)
    
    try:
        me = await bot.get_me()
        print(f"Bot: @{me.username}")
        print(f"Name: {me.first_name}")
        print()
    except Exception as e:
        print(f"Error: {e}")
        return
    
    # Пробуем разные форматы ID
    test_ids = [
        "-1003814774379",
        "-1003814774379",
        "3814774379",
        "@channel_username",  # замените на имя канала
    ]
    
    for chat_id in test_ids:
        try:
            chat = await bot.get_chat(chat_id)
            print(f"[OK] {chat_id} -> {chat.title} ({chat.type})")
        except Exception as e:
            print(f"[X] {chat_id} -> {e}")
    
    print()
    print("Совет: Добавьте @userinfobot в канал, чтобы узнать правильный ID")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(check_chats())
