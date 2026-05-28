"""Тест парсера с ТАСС"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import feedparser
from parser import NewsParser

# Проверяем напрямую
url = "https://tass.ru/rss/v2.xml?region=ugo"
feed = feedparser.parse(url)

print(f"Proverka TASS: {url}\n")

for i, entry in enumerate(feed.entries[:10], 1):
    title = entry.get('title', 'No title')[:50]
    
    # Проверяем enclosure
    image_url = None
    if "enclosures" in entry:
        for enclosure in entry.enclosures:
            if enclosure.get("type", "").startswith("image/") or enclosure.get("href", "").endswith((".jpg", ".jpeg", ".png", ".webp")):
                image_url = enclosure.get("href")
                break
    
    has_image = "✅" if image_url else "❌"
    print(f"{i}. {title}... [{has_image}]")
    if image_url:
        print(f"   {image_url[:70]}")
    print()
