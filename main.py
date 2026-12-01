import asyncio
import logging

from aiogram import Bot, Dispatcher

from assets.config import TOKEN
from app.handlers import router



async def main():
    bot = Bot(TOKEN)
    dp = Dispatcher()
    dp.start_polling(bot)
    await dp.include_router(router)


if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен.")