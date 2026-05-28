"""Проверка конкретной новости RIA"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import feedparser

url = "https://ria.ru/export/rss2/index.xml"
feed = feedparser.parse(url)

print(f"Checking RIA.ru: {url}\n")

for i, entry in enumerate(feed.entries[:15], 1):
    title = entry.get('title', 'No title')
    
    # Ищем фото
    image_url = None
    
    # media_content
    if "media_content" in entry:
        for media in entry.media_content:
            if media.get("medium") == "image":
                image_url = media.get("url")
                break
    
    # enclosures
    if not image_url and "enclosures" in entry:
        for enclosure in entry.enclosures:
            if enclosure.get("type", "").startswith("image/"):
                image_url = enclosure.get("href")
                break
    
    # image
    if not image_url and "image" in entry:
        image_url = entry.image.get("href") or entry.image.get("url")
    
    # summary с img
    if not image_url and "summary" in entry:
        import re
        img_match = re.search(r'<img[^>]+src=["\']([^"\']+)["\']', entry.summary)
        if img_match:
            image_url = img_match.group(1)
    
    has_image = "✅" if image_url else "❌"
    print(f"{i}. {has_image} {title[:50]}...")
    if image_url:
        print(f"   {image_url[:70]}")
    print()
