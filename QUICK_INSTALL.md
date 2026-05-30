# 🚀 Быстрая установка бота на сервер

## Краткая версия команд для копирования

### 1. Подключение и подготовка
```bash
ssh user@your-server-address
```

### 2. Остановка и удаление старого бота
```bash
# Остановка
sudo systemctl stop news-bot 2>/dev/null || pkill -f "python.*main.py"

# Удаление
sudo systemctl disable news-bot 2>/dev/null
sudo rm /etc/systemd/system/news-bot.service 2>/dev/null
rm -rf /opt/news-bot
sudo systemctl daemon-reload
```

### 3. Установка нового бота
```bash
# Установка зависимостей
apt update && apt install -y python3 python3-pip python3-venv git

# Клонирование репозитория
mkdir -p /opt/news-bot
cd /opt/news-bot
git clone https://github.com/vidiovidio1904-afk/Newsbot.git .

# Создание виртуального окружения
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Настройка .env файла
```bash
cp .env.example .env
nano .env
```

Заполните:
```env
BOT_TOKEN=ваш_токен_от_BotFather
CHANNEL_ID=@ваш_канал
```

Сохраните: `Ctrl+O`, `Enter`, `Ctrl+X`

### 5. Создание systemd сервиса
```bash
cat > /etc/systemd/system/news-bot.service << 'EOF'
[Unit]
Description=Telegram News Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/news-bot
Environment="PATH=/opt/news-bot/venv/bin"
ExecStart=/opt/news-bot/venv/bin/python /opt/news-bot/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF
```

### 6. Запуск бота
```bash
sudo systemctl daemon-reload
sudo systemctl enable news-bot
sudo systemctl start news-bot
sudo systemctl status news-bot
```

### 7. Просмотр логов
```bash
journalctl -u news-bot -f
```

## Проверка работы

```bash
# Проверить, что изменения применены
grep "max_length" /opt/news-bot/ollama.py
# Должно показать: max_length: int = 2000

# Проверить версию
cd /opt/news-bot && git log -1 --oneline
# Должно показать коммит с увеличением размера статей
```

## Управление ботом

```bash
# Остановить
sudo systemctl stop news-bot

# Запустить
sudo systemctl start news-bot

# Перезапустить
sudo systemctl restart news-bot

# Статус
sudo systemctl status news-bot

# Логи
journalctl -u news-bot -n 50
```

## Обновление бота в будущем

```bash
cd /opt/news-bot
sudo systemctl stop news-bot
git pull origin main
sudo systemctl start news-bot
```

---

**Полная инструкция:** [`REINSTALL_SERVER.md`](REINSTALL_SERVER.md)  
**Репозиторий:** https://github.com/vidiovidio1904-afk/Newsbot
