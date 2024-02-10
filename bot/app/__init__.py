from aiogram.filters.callback_data import CallbackData

from app.bot.bot import bot, dp
from app.routes.routes import router
from utils.middleware import AccessMiddleware

router.message.middleware(AccessMiddleware())


