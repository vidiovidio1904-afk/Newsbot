"""Проверка извлечения фото из RSS"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import feedparser

# Проверяем News161.ru - он отдаёт 100% с фото
url = "https://news161.ru/feed/"
feed = feedparser.parse(url)

print(f"Checking: {url}\n")

for i, entry in enumerate(feed.entries[:3], 1):
    print(f"{i}. {entry.get('title', 'No title')[:60]}")
    
    # Проверяем все возможные поля с изображением
    print(f"   media_content: {entry.get('media_content', 'None')}")
    print(f"   enclosures: {entry.get('enclosures', 'None')}")
    print(f"   image: {entry.get('image', 'None')}")
    
    # Проверяем summary на наличие <img>
    summary = entry.get('summary', '')
    if '<img' in summary:
        import re
        img_match = re.search(r'<img[^>]+src=["\']([^"\']+)["\']', summary)
        if img_match:
            print(f"   IMG in summary: {img_match.group(1)[:80]}")
    else:
        print(f"   IMG in summary: No")
    
    # Проверяем content
    if 'content' in entry:
        print(f"   content: {entry.content[0].get('value', 'None')[:80]}")
    
    print()
