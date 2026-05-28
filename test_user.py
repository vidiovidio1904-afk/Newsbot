"""Тест - отправка сообщения пользователю"""
import asyncio
import os
from dotenv import load_dotenv
from telegram import Bot

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def test():
    bot = Bot(token=BOT_TOKEN)
    me = await bot.get_me()
    
    print(f"Бот: @{me.username}")
    print()
    print("Теперь введите ваш ID в Telegram (не канала, а ваш личный):")
    print("1. Откройте @userinfobot")
    print("2. Нажмите Start")
    print("3. Он покажет ваш ID")
    print()
    
    # Ждём ввод
    user_id = input("Введите ваш ID: ").strip()
    
    if user_id:
        try:
            await bot.send_message(
                chat_id=user_id,
                text="✅ Бот работает! Тестовое сообщение.",
            )
            print("\n[OK] Сообщение отправлено!")
            print("Проверьте Telegram!")
        except Exception as e:
            print(f"\n[ERROR] {e}")
            print("Убедитесь, что вы запускали бота (@News_gt_bot)")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
