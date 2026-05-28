"""Проверка фото в RSS-лентах"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import feedparser
from config import RSS_FEEDS

print("Proverka foto v RSS-lentah...\n")

for feed_info in RSS_FEEDS:
    print(f"[SOURCE] {feed_info['name']}")
    
    try:
        feed = feedparser.parse(feed_info["url"])
        
        if not feed.entries:
            print(f"   [WARN] Empty feed")
            continue
        
        with_photo = 0
        without_photo = 0
        
        for entry in feed.entries[:10]:
            has_image = False
            
            # Проверяем media:content
            if "media_content" in entry:
                for media in entry.media_content:
                    if media.get("medium") == "image":
                        has_image = True
                        break
            
            # Проверяем enclosure
            if not has_image and "enclosures" in entry:
                for enclosure in entry.enclosures:
                    if enclosure.get("type", "").startswith("image/"):
                        has_image = True
                        break
            
            # Проверяем image
            if not has_image and "image" in entry:
                has_image = True
            
            # Проверяем summary с img
            if not has_image and "summary" in entry:
                import re
                if re.search(r'<img[^>]+src=', entry.summary):
                    has_image = True
            
            if has_image:
                with_photo += 1
            else:
                without_photo += 1
        
        print(f"   [OK] News: {len(feed.entries)}")
        print(f"   With photo: {with_photo}/10")
        print(f"   Without photo: {without_photo}/10")
            
    except Exception as e:
        print(f"   [ERROR] {e}")
    
    print()
