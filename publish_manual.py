#!/usr/bin/env python3
import asyncio
from telegram import Bot
from parser import NewsParser

BOT_TOKEN=None
CHANNEL_ID=None
with open('.env')as f:
    for line in f:
        line=line.strip()
        if line.startswith('BOT_TOKEN='):BOT_TOKEN=line.split('=',1)[1]
        if line.startswith('CHANNEL_ID='):CHANNEL_ID=line.split('=',1)[1]

print(f"CHANNEL_ID: {CHANNEL_ID}")
print(f"BOT_TOKEN: {BOT_TOKEN[:20]}...")

async def publish():
    parser=NewsParser()
    news_list=parser.parse_feeds()
    print(f"Найдено новостей: {len(news_list)}")
    if not news_list:
        print("Новых новостей нет!")
        return
    bot=Bot(token=BOT_TOKEN)
    published=0
    for i,news in enumerate(news_list):
        try:
            msg=f"📰 **{news['title']}**\n\n"
            msg+=f"{news['summary']}\n\n"
            msg+=f"━━━━━━━━━━━━━━━━━━━━\n"
            msg+=f"🕒 {news['published'][:16]}\n"
            msg+=f"📌 {news['source']}\n"
            msg+=f"{' '.join(news.get('hashtags',['#новости']))}\n"
            msg+=f"🔗 {news['link']}"
            if news.get("image"):
                await bot.send_photo(chat_id=CHANNEL_ID,photo=news["image"],caption=f"📰 **{news['title']}**\n📌 {news['source']}",parse_mode='Markdown')
                await asyncio.sleep(1)
                await bot.send_message(chat_id=CHANNEL_ID,text=msg,parse_mode='Markdown',disable_web_page_preview=True)
            else:
                await bot.send_message(chat_id=CHANNEL_ID,text=msg,parse_mode='Markdown',disable_web_page_preview=True)
            print(f"✅ Опубликовано: {news['title'][:50]}...")
            published+=1
            # Пауза между новостями (3-5 секунд)
            await asyncio.sleep(4)
        except Exception as e:
            print(f"❌ Ошибка: {e}")
            await asyncio.sleep(6)
    print(f"\n=== Опубликовано: {published}/{len(news_list)} новостей ===")

if __name__=="__main__":
    asyncio.run(publish())
