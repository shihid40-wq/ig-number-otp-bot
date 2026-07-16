from aiogram import F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton,
    WebAppInfo
)

from database import add_user, total_users

ADMIN_ID = 1351778778

menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="🌐 OPEN APP",
                web_app=WebAppInfo(
                    url="https://ig-number-otp-bot.onrender.com/"
                )
            )
        ],
        [KeyboardButton(text="🆘 SUPPORT")],
        [KeyboardButton(text="🛠 ADMIN PANEL")]
    ],
    resize_keyboard=True
)

def register_handlers(dp):

    @dp.message(CommandStart())
    async def start(message: Message):
        add_user(
            message.from_user.id,
            message.from_user.username,
            message.from_user.full_name
        )

        await message.answer(
            "🎉 স্বাগতম!\nআপনার অ্যাকাউন্ট তৈরি হয়েছে।",
            reply_markup=menu
        )

    @dp.message(F.text == "🛠 ADMIN PANEL")
    async def admin_panel(message: Message):
        if message.from_user.id != ADMIN_ID:
            await message.answer("❌ আপনি Admin নন।")
            return

        users = total_users()

        await message.answer(
            f"🛠 Admin Panel\n\n"
            f"👥 Total Users: {users}"
        )
