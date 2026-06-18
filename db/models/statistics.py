from sqlalchemy import String, DateTime, Integer, Date
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from db.base import Base
from datetime import datetime, date

class DailyStatistics(Base):
    __tablename__ = "daily_statistics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    date: Mapped[date] = mapped_column(Date, unique=True, nullable=False, index=True)
    total_downloads: Mapped[int] = mapped_column(Integer, default=0)
    successful_downloads: Mapped[int] = mapped_column(Integer, default=0)
    failed_downloads: Mapped[int] = mapped_column(Integer, default=0)
    new_users: Mapped[int] = mapped_column(Integer, default=0)
    active_users: Mapped[int] = mapped_column(Integer, default=0)
    youtube_downloads: Mapped[int] = mapped_column(Integer, default=0)
    instagram_downloads: Mapped[int] = mapped_column(Integer, default=0)
    pinterest_downloads: Mapped[int] = mapped_column(Integer, default=0)
    facebook_downloads: Mapped[int] = mapped_column(Integer, default=0)
    twitter_downloads: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<DailyStatistics date={self.date} total={self.total_downloads}>"
