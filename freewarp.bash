#!/bin/bash

# Путь к папке venv
VENV_PATH="venv"
# URL для скачивания app.py
APP_URL="https://raw.githubusercontent.com/UndefinedClear/FreeWarp/main/app.py"
APP_FILE="app.py"

# Проверка наличия app.py и скачивание, если его нет
if [ ! -f "$APP_FILE" ]; then
    echo "[⏳] Downloading app.py..."
    curl -sSL "$APP_URL" -o "$APP_FILE"
    if [ $? -ne 0 ]; then
        echo "[❌] Failed to download app.py. Check your internet connection or URL."
        exit 1
    fi
    echo "[✅] Downloaded app.py."
fi


# Проверка наличия папки venv
if [ -d "$VENV_PATH" ]; then
    echo "[⏳] Installing required libraries..."
    source venv/bin/activate
    python3 --version
    pip install requests datetime
    echo "[✅] Installed..."
    echo "[⏳] Starting app..."
    python3 app.py
else
    echo "[⏳] Creating python3 virtual environment..."
    python3 -m venv venv
    echo "[✅] Created venv."
    echo "[ℹ️] Restart script after creating venv."
fi