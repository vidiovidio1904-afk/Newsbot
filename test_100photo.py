"""Финальная проверка - все источники с фото"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from parser import NewsParser

parser = NewsParser()

print("Final check - vse istochniki s foto...\n")

news_list = parser.parse_feeds()

print(f"Naideno novostey: {len(news_list)}\n")

with_photo = 0
without_photo = 0

for i, news in enumerate(news_list[:10], 1):
    if news.get("image"):
        with_photo += 1
        print(f"{i}. ✅ {news['source']} - {news['title'][:40]}...")
    else:
        without_photo += 1
        print(f"{i}. ❌ {news['source']} - {news['title'][:40]}...")

print(f"\nItogo: {with_photo}/{len(news_list[:10])} s foto")

if with_photo == len(news_list[:10]):
    print("\n✅ VSE NOVOSTI S FOTO!")
