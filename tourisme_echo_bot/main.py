"""Точка входу: туристичний ехо-бот для Telegram (aiogram 3)."""

import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import get_token
from handlers import router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)


async def main() -> None:
    """Створює бота й диспетчер, підключає обробники та запускає опитування."""
    bot = Bot(token=get_token())
    dp = Dispatcher()
    dp.include_router(router)

    logger.info("Туристичний бот запущено. Для зупинки натисніть Ctrl+C.")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бота зупинено.")