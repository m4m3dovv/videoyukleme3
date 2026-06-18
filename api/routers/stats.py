from fastapi import APIRouter, Depends
from api.security import get_current_admin
from api.schemas.stats import DashboardStats, DailyStatsResponse
from db.base import async_session
from db.repositories.user_repo import UserRepository
from db.repositories.download_repo import DownloadRepository
from db.models.statistics import DailyStatistics
from sqlalchemy import select, func
from datetime import date, timedelta

router = APIRouter(prefix="/api/stats", tags=["statistics"])

@router.get("/dashboard", response_model=DashboardStats)
async def get_dashboard_stats(current_admin: str = Depends(get_current_admin)):
    """Dashboard statistikasını gətirir."""
    async with async_session() as session:
        user_repo = UserRepository(session)
        download_repo = DownloadRepository(session)
        
        total_users = await user_repo.get_total_count()
        active_users = await user_repo.get_active_count()
        
        # Bloklanmış istifadəçilər
        from db.models.user import User
        blocked_result = await session.execute(
            select(func.count(User.id)).where(User.is_blocked == True)
        )
        blocked_users = blocked_result.scalar_one()
        
        total_downloads = await download_repo.get_total_count()
        today_downloads = await download_repo.get_today_count()
        platform_stats = await download_repo.get_platform_stats()
        
        # Son 7 gün yükləmə
        week_ago = date.today() - timedelta(days=7)
        from db.models.download import Download
        recent_result = await session.execute(
            select(func.count(Download.id)).where(
                func.date(Download.created_at) >= week_ago
            )
        )
        recent_downloads = recent_result.scalar_one()
    
    return DashboardStats(
        total_users=total_users,
        active_users=active_users,
        blocked_users=blocked_users,
        total_downloads=total_downloads,
        today_downloads=today_downloads,
        platform_stats=platform_stats,
        recent_downloads=recent_downloads
    )

@router.get("/daily")
async def get_daily_stats(
    days: int = 30,
    current_admin: str = Depends(get_current_admin)
):
    """Günlük statistikanı gətirir."""
    async with async_session() as session:
        start_date = date.today() - timedelta(days=days)
        result = await session.execute(
            select(DailyStatistics)
            .where(DailyStatistics.date >= start_date)
            .order_by(DailyStatistics.date.desc())
        )
        stats = result.scalars().all()
    
    return {
        "stats": [
            {
                "date": s.date.isoformat(),
                "total_downloads": s.total_downloads,
                "successful_downloads": s.successful_downloads,
                "failed_downloads": s.failed_downloads,
                "youtube": s.youtube_downloads,
                "instagram": s.instagram_downloads,
                "pinterest": s.pinterest_downloads,
                "facebook": s.facebook_downloads,
                "twitter": s.twitter_downloads
            }
            for s in stats
        ]
    }

@router.get("/platforms")
async def get_platform_stats(current_admin: str = Depends(get_current_admin)):
    """Platformalara görə statistika."""
    async with async_session() as session:
        download_repo = DownloadRepository(session)
        platform_stats = await download_repo.get_platform_stats()
    
    total = sum(platform_stats.values()) or 1
    return {
        "platforms": [
            {
                "name": platform,
                "count": count,
                "percentage": round(count / total * 100, 1)
            }
            for platform, count in platform_stats.items()
        ],
        "total": sum(platform_stats.values())
    }
