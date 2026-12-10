"""Роутер туристичної логіки: поради та випадкові міста."""

import random

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

import texts

router = Router()


@router.message(Command("tip"))
@router.message(F.text == texts.BTN_TIP)
async def handle_tip(message: Message) -> None:
    await message.answer("🧭 " + random.choice(texts.TIPS))


@router.message(Command("city"))
@router.message(F.text == texts.BTN_CITY)
async def handle_city(message: Message) -> None:
    city, description = random.choice(texts.CITIES)
    await message.answer(f"🏙 {city}\n{description}")