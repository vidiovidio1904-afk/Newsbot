"""Проверка RSS-лент новостей"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import feedparser
from config import RSS_FEEDS

print("Proverka RSS-lent novostey Rostova...\n")

for feed_info in RSS_FEEDS:
    print(f"[SOURCE] {feed_info['name']}")
    print(f"   URL: {feed_info['url']}")
    
    try:
        feed = feedparser.parse(feed_info["url"])
        
        if feed.entries:
            print(f"   [OK] Works! Found: {len(feed.entries)} records")
            title = feed.entries[0].get('title', 'Bez nazvaniya')[:80]
            print(f"   Last news: {title}")
        else:
            print(f"   [WARN] Empty feed")
            
    except Exception as e:
        print(f"   [ERROR] {e}")
    
    print()
