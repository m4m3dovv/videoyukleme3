from pydantic import BaseModel
from datetime import date
from typing import Optional

class DashboardStats(BaseModel):
    total_users: int
    active_users: int
    blocked_users: int
    total_downloads: int
    today_downloads: int
    platform_stats: dict
    recent_downloads: int

class DailyStatsResponse(BaseModel):
    date: date
    total_downloads: int
    successful_downloads: int
    failed_downloads: int
    new_users: int
    active_users: int
    youtube_downloads: int
    instagram_downloads: int
    pinterest_downloads: int
    facebook_downloads: int
    twitter_downloads: int

    class Config:
        from_attributes = True
