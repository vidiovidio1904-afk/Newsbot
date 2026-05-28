"""Тест парсера - проверка фото"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from parser import NewsParser

parser = NewsParser()

print("Test parsera - proverka foto...\n")

news_list = parser.parse_feeds()

print(f"Naideno novostey: {len(news_list)}\n")

for i, news in enumerate(news_list[:10], 1):
    has_image = "✅" if news.get("image") else "❌"
    print(f"{i}. {news['title'][:50]}...")
    print(f"   Source: {news['source']}")
    print(f"   Image: {has_image}")
    if news.get("image"):
        print(f"   URL: {news['image'][:80]}")
    print()
