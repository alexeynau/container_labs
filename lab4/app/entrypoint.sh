#!/usr/bin/env bash
set -e

if [ "$1" = "init" ]; then      # <-- режим «один‑разовая инициализация»
    echo "▶️  Run DB migrations / seed data"
    python -m init_db       # любой скрипт, который готовит БД
    echo "✅ Init finished"
    exit 0
fi

# Иначе – обычный запуск приложения
exec flask run --host=0.0.0.0 --port=5000
