# 🔄 Полная переустановка бота на сервере

## Инструкция по удалению старого бота и установке нового с GitHub

### Шаг 1: Подключение к серверу

```bash
ssh user@your-server-address
# Например: ssh root@194.180.158.82
```

### Шаг 2: Остановка старого бота

#### Если бот запущен через systemd:
```bash
sudo systemctl stop news-bot
sudo systemctl disable news-bot
```

#### Если бот запущен через screen:
```bash
screen -ls
# Найдите сессию с ботом
screen -X -S bot quit
```

#### Если бот запущен через tmux:
```bash
tmux ls
# Найдите сессию с ботом
tmux kill-session -t bot
```

#### Если бот запущен напрямую:
```bash
ps aux | grep python | grep main.py
kill <PID>
# Или убить все процессы Python с ботом:
pkill -f "python.*main.py"
```

### Шаг 3: Сохранение важных данных (опционально)

Если у вас есть важные данные, сохраните их:

```bash
# Сохраните файл с последними новостями
cp /opt/news-bot/last_news.json ~/backup_last_news.json

# Сохраните .env файл с настройками
cp /opt/news-bot/.env ~/backup_env

# Или сделайте полный бэкап
tar -czf ~/news-bot-backup-$(date +%Y%m%d).tar.gz /opt/news-bot/
```

### Шаг 4: Удаление старого бота

```bash
# Удалите директорию со старым ботом
rm -rf /opt/news-bot

# Если был создан systemd сервис, удалите его
sudo rm /etc/systemd/system/news-bot.service
sudo systemctl daemon-reload
```

### Шаг 5: Установка необходимых пакетов

```bash
# Обновите систему
apt update && apt upgrade -y

# Установите Python и необходимые инструменты
apt install -y python3 python3-pip python3-venv git
```

### Шаг 6: Клонирование нового бота с GitHub

```bash
# Создайте директорию для бота
mkdir -p /opt/news-bot
cd /opt/news-bot

# Клонируйте репозиторий
git clone https://github.com/vidiovidio1904-afk/Newsbot.git .

# Проверьте, что файлы загружены
ls -la
```

Вы должны увидеть:
```
config.py
main.py
ollama.py
parser.py
requirements.txt
.env.example
README.md
UPDATE_INSTRUCTIONS.md
...
```

### Шаг 7: Создание виртуального окружения

```bash
cd /opt/news-bot

# Создайте виртуальное окружение
python3 -m venv venv

# Активируйте его
source venv/bin/activate

# Обновите pip
pip install --upgrade pip
```

### Шаг 8: Установка зависимостей

```bash
# Установите все необходимые пакеты
pip install -r requirements.txt
```

### Шаг 9: Настройка конфигурации

#### Создайте файл .env:

```bash
# Скопируйте пример
cp .env.example .env

# Отредактируйте файл
nano .env
```

#### Заполните .env файл:

```env
# Обязательные параметры
BOT_TOKEN=ваш_токен_от_BotFather
CHANNEL_ID=@ваш_канал_или_ID

# Опционально: Ollama (для AI обработки)
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=qwen2.5:0.5b

# Опционально: GigaChat (альтернатива Ollama)
GIGACHAT_CLIENT_ID=ваш_client_id
GIGACHAT_CLIENT_SECRET=ваш_secret
GIGACHAT_SCOPE=GIGACHAT_API_PERS
```

Сохраните файл: `Ctrl+O`, `Enter`, `Ctrl+X`

#### Если у вас был бэкап .env:

```bash
# Восстановите старый .env
cp ~/backup_env /opt/news-bot/.env

# Или восстановите last_news.json
cp ~/backup_last_news.json /opt/news-bot/last_news.json
```

### Шаг 10: Проверка конфигурации

```bash
# Проверьте, что токен бота указан
cat .env | grep BOT_TOKEN

# Проверьте синтаксис Python
python3 -m py_compile main.py
```

### Шаг 11: Тестовый запуск

```bash
# Активируйте виртуальное окружение (если не активировано)
source venv/bin/activate

# Запустите бота в тестовом режиме
python3 main.py
```

Вы должны увидеть:
```
INFO - Бот запущен! Интервал:60мин,Канал:@ваш_канал
INFO - ✅AI:Ollama(qwen2.5:0.5b)  # или ❌AI выключен
```

Если все работает, остановите бота: `Ctrl+C`

### Шаг 12: Настройка автозапуска (systemd)

#### Создайте systemd сервис:

```bash
sudo nano /etc/systemd/system/news-bot.service
```

#### Вставьте следующее содержимое:

```ini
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
```

Сохраните: `Ctrl+O`, `Enter`, `Ctrl+X`

#### Запустите сервис:

```bash
# Перезагрузите systemd
sudo systemctl daemon-reload

# Включите автозапуск
sudo systemctl enable news-bot

# Запустите бота
sudo systemctl start news-bot

# Проверьте статус
sudo systemctl status news-bot
```

Вы должны увидеть: `Active: active (running)`

### Шаг 13: Проверка логов

```bash
# Просмотр логов в реальном времени
journalctl -u news-bot -f

# Последние 50 строк логов
journalctl -u news-bot -n 50

# Логи за сегодня
journalctl -u news-bot --since today
```

### Шаг 14: Проверка работы бота

1. **Отправьте команду боту в Telegram:**
   - `/start` - проверка работы
   - `/stats` - статистика
   - `/latest` - последние новости

2. **Проверьте публикацию в канале:**
   - Дождитесь следующего часа (или используйте `/post` для ручной публикации)
   - Убедитесь, что статьи публикуются с новым размером (до 2000 символов)

### Шаг 15: Управление ботом

```bash
# Остановить бота
sudo systemctl stop news-bot

# Запустить бота
sudo systemctl start news-bot

# Перезапустить бота
sudo systemctl restart news-bot

# Статус бота
sudo systemctl status news-bot

# Отключить автозапуск
sudo systemctl disable news-bot
```

## Альтернативный способ: Запуск через screen

Если не хотите использовать systemd:

```bash
# Установите screen
apt install -y screen

# Создайте новую сессию
screen -S newsbot

# Активируйте виртуальное окружение
cd /opt/news-bot
source venv/bin/activate

# Запустите бота
python3 main.py

# Отсоедините сессию: Ctrl+A, затем D

# Вернуться к сессии
screen -r newsbot

# Список всех сессий
screen -ls
```

## Проверка изменений

После установки нового бота проверьте, что изменения применены:

```bash
# Проверьте версию кода
cd /opt/news-bot
git log -1

# Должен показать коммит: "📝 Увеличен размер статей с 500 до 2000 символов"

# Проверьте изменение в коде
grep "max_length" ollama.py

# Должно показать: def summarize(self, text: str, max_length: int = 2000) -> str:
```

## Устранение проблем

### Бот не запускается:

```bash
# Проверьте логи
journalctl -u news-bot -n 100

# Проверьте .env файл
cat .env

# Проверьте права доступа
ls -la /opt/news-bot/

# Проверьте виртуальное окружение
source venv/bin/activate
python3 -c "import telegram; print('OK')"
```

### Бот не публикует новости:

```bash
# Проверьте CHANNEL_ID
cat .env | grep CHANNEL_ID

# Убедитесь, что бот добавлен в канал как администратор

# Проверьте интервал публикации
cat config.py | grep CHECK_INTERVAL
```

### Статьи все еще короткие:

```bash
# Убедитесь, что код обновлен
grep "max_length" ollama.py

# Перезапустите бота
sudo systemctl restart news-bot

# Проверьте, что AI включен
journalctl -u news-bot | grep "AI"
```

## Важные замечания

✅ **Новый размер статей:** 2000 символов (было 500)  
✅ **Безопасность:** Лимит не превышает ограничение Telegram (4096 символов)  
✅ **Автозапуск:** Бот будет автоматически запускаться после перезагрузки сервера  
✅ **Логи:** Все логи доступны через `journalctl -u news-bot`

## Контакты и поддержка

- **Репозиторий:** https://github.com/vidiovidio1904-afk/Newsbot
- **Документация:** README.md в репозитории
- **Инструкция по обновлению:** UPDATE_INSTRUCTIONS.md

---

**Дата создания:** 2026-05-30  
**Версия бота:** С увеличенным размером статей (2000 символов)
