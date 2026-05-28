# 📦 Развёртывание News Bot на сервере

## 🖥 Сервер: 194.180.158.82

---

## Способ 1: Ручная установка (рекомендуется)

### 1. Подключение к серверу

```bash
# Windows (PowerShell или cmd)
ssh root@194.180.158.82

# Или используйте PuTTY
```

### 2. Установка зависимостей на сервере

```bash
# Обновление системы
apt update && apt upgrade -y

# Установка Python
apt install -y python3 python3-pip python3-venv git

# Проверка версии
python3 --version
```

### 3. Загрузка файлов бота

```bash
# Создаём директорию
mkdir -p /opt/news-bot
cd /opt/news-bot

# Вариант A: Через git (если есть репозиторий)
# git clone <ваш-репозиторий> .

# Вариант B: Через SCP (с локального компьютера)
# В новой терминале на локальном компьютере:
scp -r *.py requirements.txt .env root@194.180.158.82:/opt/news-bot/
```

### 4. Настройка и запуск

```bash
# Виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt

# Проверка .env файла
nano .env
# Убедитесь, что BOT_TOKEN и CHANNEL_ID правильные

# Тестовый запуск
python3 main.py
```

### 5. Настройка автозапуска (systemd)

```bash
# Создаём сервис
nano /etc/systemd/system/news-bot.service
```

Вставьте содержимое:
```ini
[Unit]
Description=Telegram News Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/news-bot
ExecStart=/opt/news-bot/venv/bin/python /opt/news-bot/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Включаем и запускаем
systemctl daemon-reload
systemctl enable news-bot
systemctl start news-bot

# Проверка
systemctl status news-bot
```

---

## Способ 2: Автоматическая установка

### 1. Загрузите скрипт установки

```bash
# На сервере
cd /opt
wget https://<ваш-сайт>/install.sh
chmod +x install.sh
```

### 2. Запустите установку

```bash
./install.sh
```

---

## Способ 3: Docker (рекомендуется для production)

### 1. Установка Docker

```bash
# На сервере
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
```

### 2. Запуск через Docker Compose

```bash
cd /opt/news-bot

# Сборка и запуск
docker-compose up -d

# Проверка
docker-compose ps
docker-compose logs -f
```

---

## 📋 Команды управления

### Systemd

| Команда | Описание |
|---------|----------|
| `systemctl status news-bot` | Проверка статуса |
| `systemctl stop news-bot` | Остановка |
| `systemctl start news-bot` | Запуск |
| `systemctl restart news-bot` | Перезапуск |
| `journalctl -u news-bot -f` | Просмотр логов |

### Docker

| Команда | Описание |
|---------|----------|
| `docker-compose ps` | Статус контейнера |
| `docker-compose logs -f` | Логи |
| `docker-compose down` | Остановка |
| `docker-compose up -d` | Запуск |

---

## 🔧 Проверка работы

1. **Проверьте бота в Telegram:**
   - Откройте @News_gt_bot
   - Отправьте `/start`
   - Бот должен ответить

2. **Проверьте публикацию:**
   - Отправьте `/post`
   - Проверьте канал @NewsRostovnadon

3. **Проверьте логи:**
   ```bash
   journalctl -u news-bot -f
   ```

---

## 📝 Файлы для загрузки на сервер

Обязательно загрузите:
- ✅ `main.py`
- ✅ `parser.py`
- ✅ `config.py`
- ✅ `requirements.txt`
- ✅ `.env` (с токеном и ID канала)
- ✅ `install.sh` (опционально)
- ✅ `Dockerfile` (для Docker)
- ✅ `docker-compose.yml` (для Docker)

---

## 🚀 Быстрый старт (SCP с локального компьютера)

```bash
# В PowerShell на Windows
scp c:\Users\Admin\Desktop\News\bot\*.py root@194.180.158.82:/opt/news-bot/
scp c:\Users\Admin\Desktop\News\bot\requirements.txt root@194.180.158.82:/opt/news-bot/
scp c:\Users\Admin\Desktop\News\bot\.env root@194.180.158.82:/opt/news-bot/
```
