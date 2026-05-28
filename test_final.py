"""Тест перед запуском - проверка фото"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from parser import NewsParser

parser = NewsParser()

print("Proverka pered zapuskom...\n")

news_list = parser.parse_feeds()

print(f"Naideno novostey: {len(news_list)}\n")

with_photo = 0
without_photo = 0

for i, news in enumerate(news_list[:10], 1):
    if news.get("image"):
        with_photo += 1
        print(f"{i}. ✅ {news['title'][:50]}...")
        print(f"   {news['image'][:70]}")
    else:
        without_photo += 1
        print(f"{i}. ❌ {news['title'][:50]}...")
    print()

print(f"\nItogo: {with_photo} s foto, {without_photo} bez foto")
