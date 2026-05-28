from parser import NewsParser
p = NewsParser()
news = p.parse_feeds()
print(f"Найдено новостей: {len(news)}")
for n in news[:5]:
    print(f"Заголовок: {n['title'][:50]}...")
    print(f"Фото: {n.get('image', 'НЕТ')}")
    print("---")
