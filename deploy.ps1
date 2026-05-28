# Скрипт автоматической загрузки News Bot на сервер
# Запускать из PowerShell на Windows

$SERVER = "194.180.158.82"
$USER = "root"
$REMOTE_DIR = "/opt/news-bot"
$LOCAL_DIR = "c:\Users\Admin\Desktop\News bot"

Write-Host "🚀 Загрузка News Bot на сервер $SERVER..." -ForegroundColor Green
Write-Host ""

# Проверяем наличие необходимых файлов
$files = @(
    "main.py",
    "parser.py",
    "config.py",
    "requirements.txt",
    ".env"
)

Write-Host "📋 Проверка файлов..." -ForegroundColor Yellow
foreach ($file in $files) {
    if (Test-Path "$LOCAL_DIR\$file") {
        Write-Host "  ✅ $file" -ForegroundColor Green
    } else {
        Write-Host "  ❌ $file (НЕ НАЙДЕН!)" -ForegroundColor Red
    }
}
Write-Host ""

# Проверяем SSH
Write-Host "🔐 Проверка SSH клиента..." -ForegroundColor Yellow
try {
    $sshVersion = ssh -V 2>&1
    Write-Host "  ✅ SSH установлен: $sshVersion" -ForegroundColor Green
} catch {
    Write-Host "  ❌ SSH не установлен!" -ForegroundColor Red
    Write-Host ""
    Write-Host "📝 Для установки SSH выполните в PowerShell (от имени администратора):" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "  Add-WindowsCapability -Online -Name OpenSSH.Client~~~~0.0.1.0" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Или включите через:" -ForegroundColor Yellow
    Write-Host "  Параметры → Приложения → Дополнительные компоненты → OpenSSH клиент" -ForegroundColor Cyan
    Write-Host ""
    exit 1
}
Write-Host ""

# Создаём директорию на сервере
Write-Host "📁 Создание директории на сервере..." -ForegroundColor Yellow
ssh "$USER@$SERVER" "mkdir -p $REMOTE_DIR"
if ($LASTEXITCODE -eq 0) {
    Write-Host "  ✅ Директория создана" -ForegroundColor Green
} else {
    Write-Host "  ❌ Ошибка подключения к серверу" -ForegroundColor Red
    Write-Host "  Проверьте:" -ForegroundColor Yellow
    Write-Host "  1. Сервер доступен (ping $SERVER)" -ForegroundColor White
    Write-Host "  2. SSH порт открыт (по умолчанию 22)" -ForegroundColor White
    Write-Host "  3. Правильный логин/пароль" -ForegroundColor White
    exit 1
}
Write-Host ""

# Копируем файлы через SCP
Write-Host "📦 Загрузка файлов..." -ForegroundColor Yellow
foreach ($file in $files) {
    Write-Host "  Загрузка: $file" -NoNewline
    scp "$LOCAL_DIR\$file" "$USER@$SERVER`:$REMOTE_DIR/"
    if ($LASTEXITCODE -eq 0) {
        Write-Host " ✅" -ForegroundColor Green
    } else {
        Write-Host " ❌" -ForegroundColor Red
    }
}
Write-Host ""

# Копируем скрипт установки
Write-Host "📦 Загрузка скрипта установки..." -ForegroundColor Yellow
scp "$LOCAL_DIR\install.sh" "$USER@$SERVER`:$REMOTE_DIR/"
if ($LASTEXITCODE -eq 0) {
    Write-Host "  ✅ install.sh загружен" -ForegroundColor Green
} else {
    Write-Host "  ❌ Ошибка загрузки install.sh" -ForegroundColor Red
}
Write-Host ""

# Даём инструкции по запуску
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host ""
Write-Host "✅ Загрузка завершена!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Следующие шаги:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Подключитесь к серверу:" -ForegroundColor White
Write-Host "   ssh $USER@$SERVER" -ForegroundColor Cyan
Write-Host ""
Write-Host "2. Перейдите в директорию бота:" -ForegroundColor White
Write-Host "   cd $REMOTE_DIR" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. Запустите установку:" -ForegroundColor White
Write-Host "   chmod +x install.sh" -ForegroundColor Cyan
Write-Host "   ./install.sh" -ForegroundColor Cyan
Write-Host ""
Write-Host "4. Проверьте статус бота:" -ForegroundColor White
Write-Host "   systemctl status news-bot" -ForegroundColor Cyan
Write-Host ""
Write-Host "5. Просмотр логов:" -ForegroundColor White
Write-Host "   journalctl -u news-bot -f" -ForegroundColor Cyan
Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
