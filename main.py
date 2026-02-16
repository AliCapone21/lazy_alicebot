import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN
from database.connection import init_db
from handlers import start, settings, billing, processor
from utils.middlewares import SubscriptionMiddleware, ThrottlingMiddleware

# Loglarni sozlash
logging.basicConfig(level=logging.INFO)

async def main():
    # 1. Ma'lumotlar bazasini yaratish (agar yo'q bo'lsa)
    await init_db()

    # 2. Bot va Dispatcher obyektlarini yaratish
    # MemoryStorage - FSM holatlarini vaqtincha RAMda saqlaydi
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())

    # 3. Middleware-larni ro'yxatdan o'tkazish
    dp.message.middleware(ThrottlingMiddleware())
    dp.message.middleware(SubscriptionMiddleware())

    # 4. Handlerlarni (Routerlarni) ulash
    # Tartib muhim: start har doim birinchi, processor oxirrog'ida
    dp.include_router(start.router)
    dp.include_router(settings.router)
    dp.include_router(billing.router)
    dp.include_router(processor.router)

    # 5. Botni ishga tushirish (Polling)
    print("🚀 Universal LazyBot Dispatcher Edition ishga tushdi!")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Bot to'xtatildi")