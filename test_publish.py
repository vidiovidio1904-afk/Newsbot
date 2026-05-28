"""Тестовая публикация - полная статья"""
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
    
    # Публикуем первую новость
    news = news_list[0]
    pub_date = news['published'][:16].replace('T', ' ')
    full_text = news['summary']

    print(f"\nPublikuyu novost...")
    print(f"Title: {news['title'][:60]}...")
    print(f"Text length: {len(full_text)} simvolov")
    print(f"Image: {'✅' if news.get('image') else '❌'}")
    
    try:
        # Короткая подпись для фото
        photo_caption = f"📰 **{news['title']}**\n\n📌 {news['source']}"
        
        if news.get("image"):
            # 1. Отправляем фото с заголовком
            await bot.send_photo(
                chat_id=CHANNEL_ID,
                photo=news["image"],
                caption=photo_caption,
                parse_mode="Markdown",
            )
            
            # 2. Отправляем полный текст статьи
            full_message = (
                f"{full_text}\n\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"🕒 {pub_date}\n"
                f"🔗 [Читать полностью на сайте]({news['link']})"
            )
            await bot.send_message(
                chat_id=CHANNEL_ID,
                text=full_message,
                parse_mode="Markdown",
                disable_web_page_preview=True,
            )
        else:
            # Без фото - отправляем текстом
            await bot.send_message(
                chat_id=CHANNEL_ID,
                text=f"📰 **{news['title']}**\n\n{full_message}",
                parse_mode="Markdown",
                disable_web_page_preview=True,
            )
        
        print("\n[OK] Novost' опубликована в канал!")
        print("Proverte kanal @NewsRostovnadon")
        
    except Exception as e:
        print(f"\n[ERROR] {e}")
    
    await bot.close()

if __name__ == "__main__":
    asyncio.run(test())
