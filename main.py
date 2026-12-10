import asyncio
import os
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from database.main_db import create_table
from hw import router

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()
dp.include_router(router)

async def on_startup():
    create_table()

async def main():
    await on_startup()
    print("Бот работает...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())