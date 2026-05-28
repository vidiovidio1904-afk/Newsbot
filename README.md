# 📰 Telegram-бот новостей Ростова-на-Дону

Бот автоматически собирает и публикует новости Ростова-на-Дону и Ростовской области из различных источников.

## 🚀 Возможности

- Автоматический поиск новостей каждый час
- Публикация в Telegram-канал
- RSS-ленты источников:
  - 161.ru
  - DonNews.ru
  - Rostov Gazeta
  - Expert Online
  - Regnum Юг

## 📋 Требования

- Python 3.8+
- Telegram Bot Token

## ⚙️ Установка

### 1. Создайте виртуальное окружение

```bash
python -m venv venv
```

### 2. Активируйте виртуальное окружение

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Установите зависимости

```bash
pip install -r requirements.txt
```

### 4. Настройте бота

#### Получите токен бота:
1. Откройте [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте команду `/newbot`
3. Следуйте инструкциям и получите токен

#### Создайте канал для новостей:
1. Создайте новый канал в Telegram
2. Добавьте бота в канал как администратора
3. Узнайте ID канала (можно через [@userinfobot](https://t.me/userinfobot))

#### Создайте файл `.env`:

Скопируйте `.env.example` в `.env` и заполните:

```env
BOT_TOKEN=ваш_токен_от_botfather
CHANNEL_ID=@ваш_канал или ID канала
```

## 🚀 Развёртывание на сервере

### Автоматическая загрузка (Windows PowerShell)

```powershell
.\deploy.ps1
```

### Автоматическая загрузка (Linux/Mac)

```bash
chmod +x deploy.sh
./deploy.sh
```

### Ручная установка на сервере

```bash
# Подключение к серверу
ssh root@194.180.158.82

# Создание директории
mkdir -p /opt/news-bot
cd /opt/news-bot

# Загрузка файлов (с локального компьютера)
# scp *.py root@194.180.158.82:/opt/news-bot/
# scp requirements.txt root@194.180.158.82:/opt/news-bot/
# scp .env root@194.180.158.82:/opt/news-bot/

# Установка зависимостей
apt update && apt install -y python3 python3-pip python3-venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Запуск бота
python3 main.py

# Или настройка автозапуска (systemd)
chmod +x install.sh
./install.sh
```

**Подробная инструкция:** см. [DEPLOY.md](DEPLOY.md)

## 📝 Команды бота

| Команда | Описание |
|---------|----------|
| `/start` | Запустить бота |
| `/latest` | Получить последние новости |
| `/stats` | Статистика бота |
| `/post` | Опубликовать новости вручную |
| `/help` | Справка |

## 🔧 Настройка

### Изменение интервала проверки

Откройте `config.py` и измените значение `CHECK_INTERVAL` (в секундах):

```python
CHECK_INTERVAL = 3600  # 1 час
```

### Добавление новых источников

В `config.py` добавьте новый RSS-канал в список `RSS_FEEDS`:

```python
RSS_FEEDS = [
    {
        "name": "Название источника",
        "url": "https://example.com/feed.xml",
    },
    # ...
]
```

## 📁 Структура проекта

```
News bot/
├── main.py           # Основной файл бота
├── config.py         # Конфигурация
├── parser.py         # Парсер RSS-лент
├── requirements.txt  # Зависимости
├── .env.example      # Пример конфигурации
├── .env              # Актуальная конфигурация (не в git!)
└── last_news.json    # База последних новостей (создаётся автоматически)
```

## 🛠️ Запуск в фоновом режиме

### Windows (PowerShell)

```powershell
Start-Process python -ArgumentList "main.py" -WindowStyle Hidden
```

### Linux (systemd)

Создайте файл `/etc/systemd/system/news-bot.service`:

```ini
[Unit]
Description=News Bot
After=network.target

[Service]
Type=simple
User=youruser
WorkingDirectory=/path/to/bot
ExecStart=/path/to/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Запустите:
```bash
sudo systemctl enable news-bot
sudo systemctl start news-bot
```

## 📝 Лицензия

MIT
