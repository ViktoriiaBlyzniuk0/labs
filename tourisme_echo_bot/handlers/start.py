"""Роутер привітання та довідки: /start і /help."""

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

import texts
from keyboards import main_menu

router = Router()


@router.message(CommandStart())
async def handle_start(message: Message) -> None:
    name = message.from_user.first_name if message.from_user else "мандрівнику"
    await message.answer(texts.WELCOME.format(name=name), reply_markup=main_menu())


@router.message(Command("help"))
@router.message(F.text == texts.BTN_HELP)
async def handle_help(message: Message) -> None:
    await message.answer(texts.HELP)