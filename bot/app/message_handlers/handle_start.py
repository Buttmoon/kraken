from aiogram import types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

kraken = InlineKeyboardButton(text='Кракен', callback_data='kraken')
buttons = InlineKeyboardMarkup(row_width=1, inline_keyboard=[[kraken]])


async def handle_start(message: types.Message):
    await message.answer(text=f"Добро пожаловать в бот для сервиса 777drop.", reply_markup=buttons)
