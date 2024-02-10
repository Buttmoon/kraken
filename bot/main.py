import asyncio
import logging

from app import dp, bot, router


async def main():
    dp.include_routers(router)
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
