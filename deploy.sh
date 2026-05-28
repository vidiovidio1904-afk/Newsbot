#!/bin/bash
# Скрипт автоматической загрузки News Bot на сервер
# Запускать из Linux/Mac терминала

SERVER="194.180.158.82"
USER="root"
REMOTE_DIR="/opt/news-bot"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo -e "\033[32m🚀 Загрузка News Bot на сервер $SERVER...\033[0m"
echo ""

# Проверяем наличие необходимых файлов
files=("main.py" "parser.py" "config.py" "requirements.txt" ".env")

echo -e "\033[33m📋 Проверка файлов...\033[0m"
for file in "${files[@]}"; do
    if [ -f "$SCRIPT_DIR/$file" ]; then
        echo -e "  \033[32m✅ $file\033[0m"
    else
        echo -e "  \033[31m❌ $file (НЕ НАЙДЕН!)\033[0m"
    fi
done
echo ""

# Создаём директорию на сервере
echo -e "\033[33m📁 Создание директории на сервере...\033[0m"
ssh "$USER@$SERVER" "mkdir -p $REMOTE_DIR"
if [ $? -eq 0 ]; then
    echo -e "  \033[32m✅ Директория создана\033[0m"
else
    echo -e "  \033[31m❌ Ошибка создания директории\033[0m"
    echo -e "  \033[33mПроверьте подключение к серверу (SSH)\033[0m"
    exit 1
fi
echo ""

# Копируем файлы через SCP
echo -e "\033[33m📦 Загрузка файлов...\033[0m"
for file in "${files[@]}"; do
    echo -n "  Загрузка: $file"
    scp "$SCRIPT_DIR/$file" "$USER@$SERVER:$REMOTE_DIR/"
    if [ $? -eq 0 ]; then
        echo -e " \033[32m✅\033[0m"
    else
        echo -e " \033[31m❌\033[0m"
    fi
done
echo ""

# Копируем скрипт установки
echo -e "\033[33m📦 Загрузка скрипта установки...\033[0m"
scp "$SCRIPT_DIR/install.sh" "$USER@$SERVER:$REMOTE_DIR/"
if [ $? -eq 0 ]; then
    echo -e "  \033[32m✅ install.sh загружен\033[0m"
else
    echo -e "  \033[31m❌ Ошибка загрузки install.sh\033[0m"
fi
echo ""

# Даём инструкции по запуску
echo -e "\033[36m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\033[0m"
echo ""
echo -e "\033[32m✅ Загрузка завершена!\033[0m"
echo ""
echo -e "\033[33m📝 Следующие шаги:\033[0m"
echo ""
echo -e "1. \033[37mПодключитесь к серверу:\033[0m"
echo -e "   \033[36mssh $USER@$SERVER\033[0m"
echo ""
echo -e "2. \033[37mПерейдите в директорию бота:\033[0m"
echo -e "   \033[36mcd $REMOTE_DIR\033[0m"
echo ""
echo -e "3. \033[37mЗапустите установку:\033[0m"
echo -e "   \033[36mchmod +x install.sh\033[0m"
echo -e "   \033[36m./install.sh\033[0m"
echo ""
echo -e "4. \033[37mПроверьте статус бота:\033[0m"
echo -e "   \033[36msystemctl status news-bot\033[0m"
echo ""
echo -e "5. \033[37mПросмотр логов:\033[0m"
echo -e "   \033[36mjournalctl -u news-bot -f\033[0m"
echo ""
echo -e "\033[36m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\033[0m"
