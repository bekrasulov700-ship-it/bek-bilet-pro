import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command

TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: types.Message):
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text="🚆 Chipta qidirish")],
            [types.KeyboardButton(text="📞 Yordam")]
        ],
        resize_keyboard=True
    )
    await message.answer(
        "🚆 BEK BILET PRO botiga xush kelibsiz!",
        reply_markup=keyboard
    )


@dp.message(Command("admin"))
async def admin(message: types.Message):
    if message.from_user.id != OWNER_ID:
        return await message.answer("⛔ Sizda admin huquqi yo‘q.")

    await message.answer(
        "👑 OWNER PANEL\n\n"
        "Bot boshqaruvi sizning qo‘lingizda."
    )


@dp.message(lambda m: m.text == "🚆 Chipta qidirish")
async def search(message: types.Message):
    await message.answer(
        "🚉 Chipta qidirish tizimi tayyorlanmoqda.\n"
        "Rasmiy sayt integratsiyasi keyingi bosqichda ulanadi."
    )


@dp.message(lambda m: m.text == "📞 Yordam")
async def help_user(message: types.Message):
    await message.answer("Yordam uchun bot administratori bilan bog‘laning.")


async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN kiritilmagan")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
