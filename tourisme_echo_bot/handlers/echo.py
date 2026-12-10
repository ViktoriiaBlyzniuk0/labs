"""Роутер ехо та запасних відповідей. Підключається ОСТАННІМ."""

from aiogram import F, Router
from aiogram.types import Message

import texts

router = Router()


@router.message(F.text.startswith("/"))
async def handle_unknown_command(message: Message) -> None:
    await message.answer(texts.UNKNOWN_COMMAND)


@router.message(F.text)
async def handle_echo(message: Message) -> None:
    await message.answer(texts.ECHO.format(text=message.text))


@router.message()
async def handle_non_text(message: Message) -> None:
    await message.answer(texts.NON_TEXT)