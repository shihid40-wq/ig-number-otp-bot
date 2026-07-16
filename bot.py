from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from handlers import register_handlers


def create_bot():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    register_handlers(dp)

    return bot, dp
