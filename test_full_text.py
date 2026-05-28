"""Тест получения полного текста"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from parser import NewsParser

parser = NewsParser()

print("Test polnogo teksta...\n")

news_list = parser.parse_feeds()

print(f"Naideno: {len(news_list)}\n")

for i, news in enumerate(news_list[:5], 1):
    print(f"{i}. {news['title'][:60]}...")
    print(f"   Source: {news['source']}")
    print(f"   Summary length: {len(news['summary'])} simvolov")
    print(f"   Text: {news['summary'][:200]}...")
    print()
