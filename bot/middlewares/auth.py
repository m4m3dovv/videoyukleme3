from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message
from db.base import async_session
from db.repositories.user_repo import UserRepository
from core.logger import log

class AuthMiddleware(BaseMiddleware):
    """İstifadəçini qeydiyyatdan keçirir və bloklama yoxlayır."""
    
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        if not isinstance(event, Message):
            return await handler(event, data)
        
        user = event.from_user
        if not user:
            return await handler(event, data)
        
        async with async_session() as session:
            repo = UserRepository(session)
            full_name = user.full_name or user.first_name or "İstifadəçi"
            db_user, is_new = await repo.get_or_create(
                telegram_id=user.id,
                username=user.username,
                full_name=full_name,
                first_name=user.first_name,
                last_name=user.last_name,
                language_code=user.language_code
            )
            
            if db_user.is_blocked:
                from bot.utils.messages import BLOCKED_USER
                await event.answer(BLOCKED_USER, parse_mode="HTML")
                return
            
            data["db_user"] = db_user
            data["is_new_user"] = is_new
            data["db_session"] = session
        
        log.bind(type="bot").info(f"User {user.id} ({user.username}) - {event.text or 'non-text'}")
        return await handler(event, data)
