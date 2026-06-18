from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, func
from db.models.user import User
from datetime import datetime
from typing import Optional, List

class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_telegram_id(self, telegram_id: int) -> Optional[User]:
        result = await self.session.execute(select(User).where(User.telegram_id == telegram_id))
        return result.scalar_one_or_none()

    async def create(self, telegram_id: int, username: Optional[str], full_name: str,
                     first_name: Optional[str] = None, last_name: Optional[str] = None,
                     language_code: Optional[str] = None) -> User:
        user = User(
            telegram_id=telegram_id,
            username=username,
            full_name=full_name,
            first_name=first_name,
            last_name=last_name,
            language_code=language_code
        )
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def get_or_create(self, telegram_id: int, username: Optional[str], full_name: str,
                             first_name: Optional[str] = None, last_name: Optional[str] = None,
                             language_code: Optional[str] = None) -> tuple[User, bool]:
        user = await self.get_by_telegram_id(telegram_id)
        if user:
            await self.update_last_active(telegram_id)
            return user, False
        user = await self.create(telegram_id, username, full_name, first_name, last_name, language_code)
        return user, True

    async def update_last_active(self, telegram_id: int):
        await self.session.execute(
            update(User).where(User.telegram_id == telegram_id).values(last_active=datetime.utcnow())
        )
        await self.session.commit()

    async def increment_download_count(self, telegram_id: int):
        await self.session.execute(
            update(User).where(User.telegram_id == telegram_id).values(
                download_count=User.download_count + 1
            )
        )
        await self.session.commit()

    async def block_user(self, telegram_id: int):
        await self.session.execute(
            update(User).where(User.telegram_id == telegram_id).values(is_blocked=True)
        )
        await self.session.commit()

    async def unblock_user(self, telegram_id: int):
        await self.session.execute(
            update(User).where(User.telegram_id == telegram_id).values(is_blocked=False)
        )
        await self.session.commit()

    async def get_all(self, limit: int = 100, offset: int = 0) -> List[User]:
        result = await self.session.execute(select(User).limit(limit).offset(offset).order_by(User.registered_at.desc()))
        return list(result.scalars().all())

    async def get_total_count(self) -> int:
        result = await self.session.execute(select(func.count(User.id)))
        return result.scalar_one()

    async def get_active_count(self) -> int:
        result = await self.session.execute(select(func.count(User.id)).where(User.is_active == True, User.is_blocked == False))
        return result.scalar_one()
