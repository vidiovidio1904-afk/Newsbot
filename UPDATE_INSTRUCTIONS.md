# 🔄 Инструкция по обновлению бота на сервере

## Что было изменено

**Файл:** [`ollama.py`](ollama.py:28)  
**Изменение:** Увеличен размер статей с 500 до 2000 символов  
**Строка 28:** `max_length=500` → `max_length=2000`

## Шаги для обновления на сервере

### 1. Подключитесь к серверу по SSH

```bash
ssh user@your-server-address
```

### 2. Перейдите в директорию с ботом

```bash
cd /opt/news-bot
# или другой путь, где установлен бот
```

### 3. Остановите бота

**Если бот запущен через systemd:**
```bash
sudo systemctl stop news-bot
```

**Если бот запущен через screen/tmux:**
```bash
screen -r bot  # или tmux attach
# Нажмите Ctrl+C для остановки
```

**Если бот запущен напрямую:**
```bash
ps aux | grep python | grep main.py
kill <PID>
```

### 4. Обновите код из GitHub

```bash
git pull origin main
```

Вы должны увидеть:
```
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (3/3), done.
remote: Total 3 (delta 2), reused 3 (delta 2), pack-reused 0
Unpacking objects: 100% (3/3), done.
From https://github.com/vidiovidio1904-afk/Newsbot
   883c831..6ded112  main       -> origin/main
Updating 883c831..6ded112
Fast-forward
 ollama.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### 5. Проверьте изменения (опционально)

```bash
git log -1
# Должен показать коммит: "📝 Увеличен размер статей с 500 до 2000 символов"

git diff HEAD~1 ollama.py
# Покажет изменение max_length с 500 на 2000
```

### 6. Запустите бота заново

**Если используется systemd:**
```bash
sudo systemctl start news-bot
sudo systemctl status news-bot
```

**Если используется screen:**
```bash
screen -S bot
source venv/bin/activate
python main.py
# Нажмите Ctrl+A затем D для отсоединения
```

**Если используется tmux:**
```bash
tmux new -s bot
source venv/bin/activate
python main.py
# Нажмите Ctrl+B затем D для отсоединения
```

**Если запуск напрямую:**
```bash
source venv/bin/activate
nohup python main.py > bot.log 2>&1 &
```

### 7. Проверьте работу бота

```bash
# Просмотр логов
tail -f bot.log
# или
journalctl -u news-bot -f

# Проверьте, что бот запущен
ps aux | grep python | grep main.py
```

### 8. Проверьте результат

- Дождитесь публикации следующей новости в канале
- Убедитесь, что статьи стали длиннее (до 2000 символов вместо 500)
- Проверьте, что текст не обрезается некорректно

## Важные замечания

⚠️ **Лимит Telegram:** Помните, что Telegram имеет лимит в 4096 символов на одно сообщение. Новый лимит в 2000 символов безопасен и не превысит этот лимит.

✅ **AI обработка:** Если у вас включен Ollama или GigaChat, AI будет создавать более подробные изложения статей (до 2000 символов).

📊 **Без AI:** Если AI выключен, статьи будут обрезаться до 2000 символов вместо 500.

## Откат изменений (если нужно)

Если по какой-то причине нужно вернуться к старой версии:

```bash
cd /opt/news-bot
git revert HEAD
git push origin main
# Затем повторите шаги 3-6
```

Или вручную измените в [`ollama.py`](ollama.py:28):
```python
def summarize(self, text: str, max_length: int = 500) -> str:
```

## Контакты

Если возникли проблемы:
- Проверьте логи: `tail -f bot.log` или `journalctl -u news-bot -f`
- Убедитесь, что виртуальное окружение активировано
- Проверьте, что все зависимости установлены: `pip install -r requirements.txt`

---

**Дата изменения:** 2026-05-30  
**Коммит:** 6ded112  
**Автор:** News Bot Developer
