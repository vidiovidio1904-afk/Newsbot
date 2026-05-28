"""Тест парсера новостей"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from parser import NewsParser

parser = NewsParser()

print("Testiruem parser novostey...\n")

news_list = parser.parse_feeds()

print(f"Naideno novostey: {len(news_list)}\n")

for i, news in enumerate(news_list[:5], 1):
    print(f"{i}. {news['title']}")
    print(f"   Source: {news['source']}")
    print(f"   Link: {news['link'][:60]}...")
    print()

if news_list:
    print("[OK] Novosti naideny!")
else:
    print("[WARN] Novostey net")
