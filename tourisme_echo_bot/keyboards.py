"""Клавіатури бота."""

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

import texts


def main_menu() -> ReplyKeyboardMarkup:
    """Головне меню з кнопками."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=texts.BTN_TIP), KeyboardButton(text=texts.BTN_CITY)],
            [KeyboardButton(text=texts.BTN_HELP)],
        ],
        resize_keyboard=True,
    )