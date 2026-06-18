from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from db.base import async_session
from db.models.statistics import DailyStatistics
from db.repositories.download_repo import DownloadRepository
from db.repositories.user_repo import UserRepository
from sqlalchemy import select
from datetime import date, timedelta
from core.logger import log
import os

scheduler = AsyncIOScheduler()

async def update_daily_statistics():
    """Günlük statistikanı yeniləyir."""
    try:
        today = date.today()
        async with async_session() as session:
            download_repo = DownloadRepository(session)
            user_repo = UserRepository(session)
            
            # Statistika yenilə
            platform_stats = await download_repo.get_platform_stats()
            daily = await download_repo.get_daily_stats(today)
            
            # Mövcud statistikanı yoxla
            result = await session.execute(
                select(DailyStatistics).where(DailyStatistics.date == today)
            )
            stat = result.scalar_one_or_none()
            
            if not stat:
                stat = DailyStatistics(date=today)
                session.add(stat)
            
            stat.total_downloads = daily["total"]
            stat.successful_downloads = daily["success"]
            stat.failed_downloads = daily["failed"]
            stat.youtube_downloads = platform_stats.get("youtube", 0)
            stat.instagram_downloads = platform_stats.get("instagram", 0)
            stat.pinterest_downloads = platform_stats.get("pinterest", 0)
            stat.facebook_downloads = platform_stats.get("facebook", 0)
            stat.twitter_downloads = platform_stats.get("twitter", 0)
            
            await session.commit()
            log.bind(type="bot").info(f"Daily statistics updated for {today}")
    except Exception as e:
        log.error(f"Statistics update error: {e}")

async def cleanup_temp_files():
    """Köhnə müvəqqəti faylları silir."""
    try:
        temp_dir = "/tmp/tg_video_downloads"
        if not os.path.exists(temp_dir):
            return
        
        import time
        now = time.time()
        count = 0
        for filename in os.listdir(temp_dir):
            filepath = os.path.join(temp_dir, filename)
            if os.path.isfile(filepath):
                if now - os.path.getmtime(filepath) > 3600:  # 1 saat
                    os.remove(filepath)
                    count += 1
        
        if count > 0:
            log.bind(type="bot").info(f"Cleaned up {count} temp files")
    except Exception as e:
        log.error(f"Cleanup error: {e}")

def setup_scheduler():
    """Scheduler-i quraşdırır."""
    scheduler.add_job(update_daily_statistics, CronTrigger(minute="*/30"))
    scheduler.add_job(cleanup_temp_files, CronTrigger(hour="*/2"))
    scheduler.start()
    log.bind(type="bot").info("Scheduler started")
    return scheduler
