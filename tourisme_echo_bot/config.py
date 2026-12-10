"""Налаштування: токен береться зі змінних оточення (файл .env)."""

import os

from dotenv import load_dotenv

# Читає файл .env та додає його значення до змінних оточення
load_dotenv()


def get_token() -> str:
    """Повертає токен бота або зупиняє програму з зрозумілим повідомленням."""
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "Не знайдено BOT_TOKEN. Створіть файл .env за зразком "
            ".env.example та вкажіть у ньому токен від @BotFather."
        )
    return token