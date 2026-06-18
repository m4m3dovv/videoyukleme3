import asyncio
import redis.asyncio as aioredis
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.redis import RedisStorage

from core.config import settings
from core.logger import log
from db.base import init_db
from bot.handlers import start_router, profile_router, help_router, download_router
from bot.middlewares import AuthMiddleware, RateLimitMiddleware
from bot.services.scheduler import setup_scheduler

async def on_startup(bot: Bot):
    """Bot başladıqda çağırılır."""
    await init_db()
    log.bind(type="bot").info("Bot started successfully!")
    
    # Admin-lərə bildirim
    for admin_id in settings.admin_ids_list:
        try:
            await bot.send_message(admin_id, "✅ Bot uğurla başladı!")
        except Exception:
            pass

async def on_shutdown(bot: Bot):
    """Bot dayandıqda çağırılır."""
    log.bind(type="bot").info("Bot shutting down...")
    for admin_id in settings.admin_ids_list:
        try:
            await bot.send_message(admin_id, "⚠️ Bot dayandırıldı!")
        except Exception:
            pass

async def main():
    """Əsas funksiya."""
    log.bind(type="bot").info("Starting Telegram Video Downloader Bot...")
    
    # Redis
    redis_client = aioredis.from_url(settings.redis_url, decode_responses=True)
    storage = RedisStorage(redis=redis_client)
    
    # Bot
    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    # Dispatcher
    dp = Dispatcher(storage=storage)
    
    # Middleware
    dp.message.middleware(AuthMiddleware())
    dp.message.middleware(RateLimitMiddleware(redis_client=redis_client, limit=settings.RATE_LIMIT))
    
    # Routerlər
    dp.include_router(start_router)
    dp.include_router(profile_router)
    dp.include_router(help_router)
    dp.include_router(download_router)
    
    # Startup/Shutdown
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    
    # Scheduler
    setup_scheduler()
    
    # Polling başlat
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()
        await redis_client.close()

if __name__ == "__main__":
    asyncio.run(main())
