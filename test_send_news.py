"""Тест публикации с полным текстом"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import asyncio
import os
from dotenv import load_dotenv
from telegram import Bot
from parser import NewsParser

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

async def test():
    bot = Bot(token=BOT_TOKEN)
    parser = NewsParser()
    
    print(f"Bot: @{(await bot.get_me()).username}")
    print(f"Channel: {CHANNEL_ID}")
    print()
    
    # Получаем новости
    news_list = parser.parse_feeds()
    print(f"Naideno novostey: {len(news_list)}")
    
    if not news_list:
        print("Novostey net")
        return
    
    # Публикуем первые 5 новостей
    for i, news in enumerate(news_list[:5], 1):
        pub_date = news['published'][:16].replace('T', ' ')
        
        message = (
            f"📰 **{news['title']}**\n\n"
            f"📝 {news['summary'][:1500]}\n\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"📌 Источник: {news['source']}\n"
            f"🕒 {pub_date}\n"
            f"🔗 [Полная версия]({news['link']})"
        )
        
        print(f"\n{i}. {news['title'][:50]}...")
        print(f"   Image: {'✅' if news.get('image') else '❌'}")
        print(f"   Summary: {len(news['summary'])} simvolov")
        
        try:
            if news.get("image"):
                await bot.send_photo(
                    chat_id=CHANNEL_ID,
                    photo=news["image"],
                    caption=message,
                    parse_mode="Markdown",
                )
            else:
                await bot.send_message(
                    chat_id=CHANNEL_ID,
                    text=message,
                    parse_mode="Markdown",
                )
            print(f"   [OK] Otpravleno v kanal!")
        except Exception as e:
            print(f"   [ERROR] {e}")
    
    await bot.close()
    print("\n\nGotovo! Proverte kanal @NewsRostovnadon")

if __name__ == "__main__":
    asyncio.run(test())
