import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = 9204191431:AAErreEpZ6JoeIJDv0iSfM8nkhL2A9fIsLI

bot = Bot(token=TOKEN)
dp = Dispatcher()

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🖥 Собрать компьютер")],
        [KeyboardButton(text="🔧 Апгрейд ПК")],
        [KeyboardButton(text="🤖 ИИ-помощник")],
        [KeyboardButton(text="ℹ️ О проекте")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Добро пожаловать в PC Builder!\n\n"
        "Собирай компьютеры, сравнивай цены "
        "и проверяй совместимость комплектующих.",
        reply_markup=keyboard
    )

@dp.message()
async def menu(message: Message):
    await message.answer("Эта функция пока в разработке.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
