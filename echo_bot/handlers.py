"""Обробники повідомлень ехо-бота."""

from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def handle_start(message: Message) -> None:
    name = message.from_user.first_name if message.from_user else "друже"
    await message.answer(
        f"Привіт, {name}! 👋\n"
        "Я ехо-бот: надішліть мені будь-яке повідомлення, і я його повторю."
    )


@router.message(Command("help"))
async def handle_help(message: Message) -> None:
    await message.answer(
        "ℹ️ Просто напишіть мені щось (текст, фото, стікер, голосове) "
        "і я надішлю те саме у відповідь.\n\n"
        "/start — привітання\n"
        "/help — ця довідка"
    )


@router.message()
async def handle_echo(message: Message) -> None:
    """Повторює будь-яке повідомлення. Має стояти ОСТАННІМ у файлі."""
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("🤷 Цей тип повідомлення я повторити не можу.")