"""Проверка бота и его чатов"""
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
    print(f"Name: {me.first_name}")
    print(f"Can join groups: {me.can_join_groups}")
    print(f"Can read messages: {me.can_read_all_group_messages}")
    print()
    print("Если канал приватный, бот должен быть добавлен как участник.")
    print()
    print("Проверьте ID канала:")
    print("1. Откройте канал в Telegram")
    print("2. Нажмите на название канала")
    print("3. Пролистайте вниз до 'ID канала' или 'Username'")
    print("4. ID должен выглядеть как: -100xxxxxxxxxx")
    print()
    print("Или добавьте @userinfobot в канал — он покажет ID")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
