"""Тест публикации с новыми функциями"""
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

def get_hashtags(news):
    hashtags = ["#новости"]
    source = news.get("source", "").lower()
    if "161" in source or "rostov" in source:
        hashtags.extend(["#Ростов", "#РостовНаДону", "#РостовскаяОбласть"])
    elif "lenta" in source:
        hashtags.append("#Россия")
    elif "ria" in source:
        hashtags.append("#РИА")
    title = news.get("title", "").lower()
    if any(word in title for word in ["украин", "сво", "арми", "воен"]):
        hashtags.extend(["#СВО", "#Украина"])
    if any(word in title for word in ["пожар", "мчс", "спас"]):
        hashtags.append("#Происшествия")
    if any(word in title for word in ["футбол", "спорт", "хокке", "кхл"]):
        hashtags.append("#Спорт")
    return " ".join(hashtags[:5])

async def test():
    bot = Bot(token=BOT_TOKEN)
    parser = NewsParser()
    
    print(f"Bot: @{(await bot.get_me()).username}")
    print(f"Channel: {CHANNEL_ID}")
    print()
    
    news_list = parser.parse_feeds()
    print(f"Naideno novostey: {len(news_list)}")
    
    if not news_list:
        print("Novostey net")
        return
    
    for i, news in enumerate(news_list[:5], 1):
        pub_date = news['published'][:16].replace('T', ' ')
        hashtags = get_hashtags(news)
        summary = news['summary'][:700] + "..." if len(news['summary']) > 700 else news['summary']
        
        message = (
            f"📰 **{news['title']}**\n\n"
            f"📝 {summary}\n\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"📌 Источник: {news['source']}\n"
            f"🕒 {pub_date}\n"
            f"{hashtags}\n"
            f"🔗 [Полная версия]({news['link']})"
        )
        
        print(f"\n{i}. {news['title'][:50]}...")
        print(f"   Image: {'✅' if news.get('image') else '❌'}")
        print(f"   Hashtags: {hashtags}")
        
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
            print(f"   [OK] Otpravleno!")
        except Exception as e:
            print(f"   [ERROR] {e}")
    
    await bot.close()
    print("\n\nProverte kanal @NewsRostovnadon")

if __name__ == "__main__":
    asyncio.run(test())
