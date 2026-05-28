# Dockerfile для News Bot

FROM python:3.12-slim

# Рабочая директория
WORKDIR /app

# Устанавливаем зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем файлы бота
COPY *.py .
COPY .env .

# Запускаем бота
CMD ["python", "main.py"]
