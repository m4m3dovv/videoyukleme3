from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserResponse(BaseModel):
    id: int
    telegram_id: int
    username: Optional[str]
    full_name: str
    is_active: bool
    is_blocked: bool
    download_count: int
    registered_at: datetime
    last_active: datetime

    class Config:
        from_attributes = True

class UserListResponse(BaseModel):
    users: list[UserResponse]
    total: int
    page: int
    per_page: int

class UserActionRequest(BaseModel):
    telegram_id: int
