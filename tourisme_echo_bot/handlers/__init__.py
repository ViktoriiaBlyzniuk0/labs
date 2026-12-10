"""Збирає всі роутери в один головний роутер.

ПОРЯДОК ВАЖЛИВИЙ: aiogram бере перший обробник, що підійшов.
Тому «загальний» роутер echo завжди підключається ОСТАННІМ.
"""

from aiogram import Router

from . import echo, start, tourism

router = Router()
router.include_routers(
    start.router,    # /start, /help
    tourism.router,  # /tip, /city
    echo.router,     # невідомі команди, ехо, не-текст (останній!)
)