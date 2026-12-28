#!/usr/bin/env bash
# run.sh — автоматический запуск проекта:
# 1) создаёт виртуальное окружение (если его нет)
# 2) активирует его
# 3) устанавливает зависимости из requirements.txt
# 4) запускает приложение

set -e  # останавливаться при первой ошибке

# Перейти в папку, где лежит этот скрипт (можно запускать из любой директории)
cd "$(dirname "$0")"

VENV_DIR="venv"
APP="${1:-hello_window.py}"   # по умолчанию hello_window.py, можно передать свой файл

# --- 1. Создание виртуального окружения (если отсутствует) ---
if [ ! -f "$VENV_DIR/bin/activate" ]; then
    echo ">> Виртуальное окружение не найдено. Создаю..."
    python3 -m venv "$VENV_DIR"
fi

# --- 2. Активация виртуального окружения ---
echo ">> Активирую виртуальное окружение..."
source "$VENV_DIR/bin/activate"
echo "   Python: $(which python)"

# --- 3. Установка зависимостей ---
if [ -f requirements.txt ]; then
    echo ">> Устанавливаю зависимости (pip install -r requirements.txt)..."
    pip install --quiet -r requirements.txt
fi

# --- 4. Запуск приложения ---
echo ">> Запускаю $APP..."
python "$APP"
