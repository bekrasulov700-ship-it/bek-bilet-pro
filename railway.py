

import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())


class TicketSearch(StatesGroup):
    departure = State()
    destination = State()
    travel_date = State()


@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await state.clear()

    keyboard = types.ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text="🚆 Chipta qidirish")],
            [types.KeyboardButton(text="📞 Yordam")]
        ],
        resize_keyboard=True
    )

    await message.answer(
        "🚆 BEK BILET PRO\n\n"
        "Temiryo‘l chiptalarini qidirish botiga xush kelibsiz!",
        reply_markup=keyboard
    )


@dp.message(lambda m: m.text == "🚆 Chipta qidirish")
async def search(message: types.Message, state: FSMContext):
    await state.set_state(TicketSearch.departure)
    await message.answer(
        "🚉 Qayerdan ketmoqchisiz?\n"
        "Masalan: Toshkent"
    )


@dp.message(TicketSearch.departure)
async def departure(message: types.Message, state: FSMContext):
    await state.update_data(departure=message.text)
    await state.set_state(TicketSearch.destination)
    await message.answer(
        "🚉 Qayerga bormoqchisiz?\n"
        "Masalan: Samarqand"
    )


@dp.message(TicketSearch.destination)
async def destination(message: types.Message, state: FSMContext):
    await state.update_data(destination=message.text)
    await state.set_state(TicketSearch.travel_date)
    await message.answer(
        "📅 Safar sanasini kiriting.\n"
        "Masalan: 25.12.2026"
    )


@dp.message(TicketSearch.travel_date)
async def travel_date(message: types.Message, state: FSMContext):
    data = await state.get_data()

    await message.answer(
        "🎫 BUYURTMA MA'LUMOTLARI\n\n"
        f"🚉 Ketish: {data['departure']}\n"
        f"🚉 Borish: {data['destination']}\n"
        f"📅 Sana: {message.text}\n\n"
        "Rasmiy saytda chipta qidirishni davom ettiring:\n"
        "https://eticket.uzrailpass.uz/"
    )

    await state.clear()


@dp.message(lambda m: m.text == "📞 Yordam")
async def help_user(message: types.Message):
    await message.answer("Yordam uchun administratorga murojaat qiling.")


@dp.message(lambda m: m.text == "/admin")
async def admin(message: types.Message):
    if message.from_user.id != OWNER_ID:
        return await message.answer("⛔ Ruxsat yo‘q.")

    await message.answer("👑 BEK BILET PRO — OWNER PANEL")


async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN sozlanmagan")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
