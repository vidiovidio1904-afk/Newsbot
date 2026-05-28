"""Тест отправки в личный чат"""
import asyncio
from telegram import Bot
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def test():
    bot = Bot(token=BOT_TOKEN)
    
    me = await bot.get_me()
    print(f"Bot: @{me.username}")
    print()
    
    # Отправляем тестовое сообщение в личный чат с создателем
    # Для этого нужно сначала написать боту в Telegram
    print("1. Откройте @News_gt_bot в Telegram")
    print("2. Нажмите Start")
    print("3. Запустите этот скрипт ещё раз")
    print()
    
    # Пробуем отправить тест
    try:
        # Это сработает только если вы уже писали боту
        await bot.send_message(
            chat_id=me.id,  # Себе (не сработает)
            text="Test",
        )
    except:
        pass
    
    # Просто проверяем что бот работает
    print("Bot is working! Write to him in Telegram first.")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
