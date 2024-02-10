from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
import app.message_handlers as handlers

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await handlers.handle_start(message)
