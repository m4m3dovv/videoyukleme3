from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, func, and_
from db.models.download import Download
from datetime import datetime, date
from typing import Optional, List

class DownloadRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user_id: int, telegram_id: int, url: str, platform: str) -> Download:
        download = Download(
            user_id=user_id,
            telegram_id=telegram_id,
            url=url,
            platform=platform,
            status="pending"
        )
        self.session.add(download)
        await self.session.commit()
        await self.session.refresh(download)
        return download

    async def update_status(self, download_id: int, status: str, title: Optional[str] = None,
                             file_size: Optional[float] = None, duration: Optional[int] = None,
                             error_message: Optional[str] = None):
        values = {"status": status}
        if title:
            values["title"] = title
        if file_size:
            values["file_size"] = file_size
        if duration:
            values["duration"] = duration
        if error_message:
            values["error_message"] = error_message
        if status in ("success", "failed"):
            values["completed_at"] = datetime.utcnow()
        await self.session.execute(update(Download).where(Download.id == download_id).values(**values))
        await self.session.commit()

    async def get_by_user(self, telegram_id: int, limit: int = 10) -> List[Download]:
        result = await self.session.execute(
            select(Download).where(Download.telegram_id == telegram_id).order_by(Download.created_at.desc()).limit(limit)
        )
        return list(result.scalars().all())

    async def get_total_count(self) -> int:
        result = await self.session.execute(select(func.count(Download.id)))
        return result.scalar_one()

    async def get_today_count(self) -> int:
        today = date.today()
        result = await self.session.execute(
            select(func.count(Download.id)).where(func.date(Download.created_at) == today)
        )
        return result.scalar_one()

    async def get_platform_stats(self) -> dict:
        result = await self.session.execute(
            select(Download.platform, func.count(Download.id)).group_by(Download.platform)
        )
        return {row[0]: row[1] for row in result.all()}

    async def get_daily_stats(self, target_date: date) -> dict:
        result = await self.session.execute(
            select(
                func.count(Download.id).label("total"),
                func.sum((Download.status == "success").cast(func.Integer)).label("success"),
                func.sum((Download.status == "failed").cast(func.Integer)).label("failed")
            ).where(func.date(Download.created_at) == target_date)
        )
        row = result.one()
        return {"total": row[0] or 0, "success": row[1] or 0, "failed": row[2] or 0}
