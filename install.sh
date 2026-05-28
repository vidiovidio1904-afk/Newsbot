#!/bin/bash

# Скрипт установки и запуска новостного бота на Linux сервере

echo "🤖 Установка News Bot на сервер..."

# Обновляем систему
sudo apt update && sudo apt upgrade -y

# Устанавливаем Python 3.10+
sudo apt install -y python3 python3-pip python3-venv

# Создаём директорию для бота
BOT_DIR="/opt/news-bot"
sudo mkdir -p $BOT_DIR
sudo chown $USER:$USER $BOT_DIR

echo "📁 Директория создана: $BOT_DIR"

# Копируем файлы бота (из текущей папки)
echo "📦 Копирование файлов..."
cp -r *.py requirements.txt .env* $BOT_DIR/

# Переходим в директорию бота
cd $BOT_DIR

# Создаём виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# Устанавливаем зависимости
pip install --upgrade pip
pip install -r requirements.txt

echo "✅ Зависимости установлены"

# Создаём systemd сервис
echo "🔧 Настройка автозапуска..."

sudo tee /etc/systemd/system/news-bot.service > /dev/null <<EOF
[Unit]
Description=Telegram News Bot
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$BOT_DIR
ExecStart=$BOT_DIR/venv/bin/python $BOT_DIR/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Перезапускаем systemd и запускаем бота
sudo systemctl daemon-reload
sudo systemctl enable news-bot
sudo systemctl start news-bot

echo ""
echo "✅ Бот установлен и запущен!"
echo ""
echo "Полезные команды:"
echo "  sudo systemctl status news-bot  - Проверка статуса"
echo "  sudo systemctl stop news-bot    - Остановка"
echo "  sudo systemctl restart news-bot - Перезапуск"
echo "  sudo journalctl -u news-bot -f  - Просмотр логов"
