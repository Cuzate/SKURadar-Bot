"""
Файл конфигурации проекта.
Все настройки загружаются из .env
"""

import os
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()

# =====================================
# API МАРКЕТПЛЕЙСА
# =====================================

API_KEY = os.getenv("MARKETPLACE_API_KEY")
BASE_URL = os.getenv("MARKETPLACE_BASE_URL")

# =====================================
# TELEGRAM
# =====================================

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# =====================================
# DATABASE
# =====================================

DATABASE_NAME = os.getenv(
    "DATABASE_NAME",
    "logs/database.db"
)

# =====================================
# Интервал проверки
# =====================================

CHECK_INTERVAL = int(
    os.getenv(
        "CHECK_INTERVAL",
        "3600"
    )
)

# =====================================
# ЛОГИРОВАНИЕ
# =====================================

LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO"
)
# ==========================
# OZON
# ==========================

OZON_CLIENT_ID = os.getenv(
    "OZON_CLIENT_ID"
)

OZON_API_KEY = os.getenv(
    "OZON_API_KEY"
)

# ===============================
# РЕЖИМЫ БОТА
# ===============================

DEBUG = False # DEBUG = TRUE - tester mode
MAINTENANCE_MODE = False # MAINTENANCE_MODE = True - bot working for everyone