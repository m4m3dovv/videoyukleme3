from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message
import redis.asyncio as aioredis
from core.config import settings
from core.logger import log

class RateLimitMiddleware(BaseMiddleware):
    """Rate limit middleware - spam qoruması."""
    
    def __init__(self, redis_client: aioredis.Redis, limit: int = 5):
        self.redis = redis_client
        self.limit = limit  # seconds
        super().__init__()
    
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
        
        # Admin-lər üçün rate limit yoxdur
        if user.id in settings.admin_ids_list:
            return await handler(event, data)
        
        key = f"rate_limit:{user.id}"
        
        try:
            count = await self.redis.get(key)
            if count and int(count) >= 3:
                ttl = await self.redis.ttl(key)
                from bot.utils.messages import RATE_LIMIT_ERROR
                await event.answer(RATE_LIMIT_ERROR.format(seconds=ttl), parse_mode="HTML")
                log.bind(type="bot").warning(f"Rate limit triggered for user {user.id}")
                return
            
            pipe = self.redis.pipeline()
            pipe.incr(key)
            pipe.expire(key, self.limit)
            await pipe.execute()
        except Exception as e:
            log.error(f"Redis rate limit error: {e}")
        
        return await handler(event, data)
