import asyncio
import os
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from hw import router

load_dotenv()
bot = Bot(token="your-token")
dp = Dispatcher()
dp.include_router(router)

async def main():
    print("Бот работает...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())