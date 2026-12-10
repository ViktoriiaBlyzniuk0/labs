"""Налаштування: токен береться з файлу .env, а не з коду."""

import os

from dotenv import load_dotenv

# Читає файл .env і додає його значення до змінних оточення
load_dotenv()


def get_token() -> str:
    """Повертає токен бота або зупиняє програму з зрозумілим повідомленням."""
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "Не знайдено BOT_TOKEN. Створіть файл .env поряд із main.py "
            "і запишіть у ньому: BOT_TOKEN=ваш_токен"
        )
    return token