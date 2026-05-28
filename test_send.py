"""Тест отправки в канал"""
import asyncio
from telegram import Bot
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

async def test():
    bot = Bot(token=BOT_TOKEN)
    
    print(f"Token: {BOT_TOKEN[:20]}...")
    print(f"Channel ID from env: {CHANNEL_ID}")
    print(f"Channel ID type: {type(CHANNEL_ID)}")
    
    # Пробуем разные варианты ID
    variants = [
        CHANNEL_ID,
        int(CHANNEL_ID) if CHANNEL_ID.isdigit() or CHANNEL_ID.startswith('-') else CHANNEL_ID,
        CHANNEL_ID.replace('@', ''),
    ]
    
    for chat_id in variants:
        try:
            chat = await bot.get_chat(chat_id)
            print(f"\n[OK] Found: {chat.title}")
            print(f"Type: {chat.type}")
            print(f"ID: {chat.id}")
            
            # Пробуем отправить сообщение
            await bot.send_message(
                chat_id=chat_id,
                text="✅ Тест от бота новостей!",
            )
            print("\n[OK] Сообщение отправлено!")
            break
            
        except Exception as e:
            print(f"\n[X] {chat_id}: {e}")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
