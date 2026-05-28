"""Проверка фото в ТАСС"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import feedparser

url = "https://tass.ru/rss/v2.xml?region=ugo"
feed = feedparser.parse(url)

print(f"Checking: {url}\n")

for i, entry in enumerate(feed.entries[:5], 1):
    print(f"{i}. {entry.get('title', 'No title')[:60]}")
    
    # Проверяем все поля
    print(f"   media_content: {entry.get('media_content', 'None')[:100] if entry.get('media_content') else 'None'}")
    print(f"   media_thumbnail: {entry.get('media_thumbnail', 'None')[:100] if entry.get('media_thumbnail') else 'None'}")
    print(f"   enclosures: {entry.get('enclosures', 'None')}")
    print(f"   image: {entry.get('image', 'None')}")
    
    # Проверяем summary
    summary = entry.get('summary', '')
    if '<img' in summary:
        import re
        img_match = re.search(r'<img[^>]+src=["\']([^"\']+)["\']', summary)
        if img_match:
            print(f"   IMG in summary: {img_match.group(1)[:80]}")
    
    print()
