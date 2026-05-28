import os
from dotenv import load_dotenv
load_dotenv()

BOT_TOKEN=os.getenv("BOT_TOKEN")
CHANNEL_ID=os.getenv("CHANNEL_ID")
GIGACHAT_CLIENT_ID=os.getenv("GIGACHAT_CLIENT_ID")
GIGACHAT_CLIENT_SECRET=os.getenv("GIGACHAT_CLIENT_SECRET")
GIGACHAT_SCOPE=os.getenv("GIGACHAT_SCOPE","GIGACHAT_API_PERS")
OLLAMA_HOST=os.getenv("OLLAMA_HOST")  # Без значения по умолчанию!
OLLAMA_MODEL=os.getenv("OLLAMA_MODEL")
USE_OLLAMA=bool(OLLAMA_HOST)
USE_GIGACHAT=bool(GIGACHAT_CLIENT_ID and GIGACHAT_CLIENT_SECRET)
USE_AI=USE_OLLAMA or USE_GIGACHAT
RSS_FEEDS=[
    {"name":"News161.ru - Все новости","url":"https://news161.ru/feed/"},
    {"name":"News161.ru - Ростов-на-Дону","url":"https://news161.ru/tag/rostov-na-donu/feed/"},
    {"name":"News161.ru - Таганрог","url":"https://news161.ru/tag/taganrog/feed/"},
    {"name":"News161.ru - Шахты","url":"https://news161.ru/tag/shahty/feed/"},
    {"name":"News161.ru - Новочеркасск","url":"https://news161.ru/tag/novocherkassk/feed/"},
    {"name":"News161.ru - Волгодонск","url":"https://news161.ru/tag/volgodonsk/feed/"},
    {"name":"News161.ru - Батайск","url":"https://news161.ru/tag/batajsk/feed/"},
    {"name":"News161.ru - Азов","url":"https://news161.ru/tag/azov/feed/"},
    {"name":"News161.ru - Каменск-Шахтинский","url":"https://news161.ru/tag/kamensk-shahtinskij/feed/"},
    {"name":"News161.ru - Сальск","url":"https://news161.ru/tag/salsk/feed/"},
    {"name":"1Rnd.ru","url":"https://www.1rnd.ru/feed/"},
]
CHECK_INTERVAL=3600
LAST_NEWS_FILE="last_news.json"
