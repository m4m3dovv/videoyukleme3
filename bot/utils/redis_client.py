import redis.asyncio as aioredis
from core.config import settings
from core.logger import log
from typing import Optional, Any
import json

class RedisCache:
    """Redis cache idarəetmə sinifi."""
    
    def __init__(self):
        self._client: Optional[aioredis.Redis] = None
    
    async def get_client(self) -> aioredis.Redis:
        if self._client is None:
            self._client = aioredis.from_url(settings.redis_url, decode_responses=True)
        return self._client
    
    async def set(self, key: str, value: Any, expire: int = 3600) -> bool:
        """Dəyəri cache-ə yaz."""
        try:
            client = await self.get_client()
            data = json.dumps(value) if not isinstance(value, str) else value
            await client.setex(key, expire, data)
            return True
        except Exception as e:
            log.error(f"Redis set error: {e}")
            return False
    
    async def get(self, key: str) -> Optional[Any]:
        """Cache-dən dəyəri oxu."""
        try:
            client = await self.get_client()
            value = await client.get(key)
            if value:
                try:
                    return json.loads(value)
                except:
                    return value
            return None
        except Exception as e:
            log.error(f"Redis get error: {e}")
            return None
    
    async def delete(self, key: str) -> bool:
        """Cache-dən dəyəri sil."""
        try:
            client = await self.get_client()
            await client.delete(key)
            return True
        except Exception as e:
            log.error(f"Redis delete error: {e}")
            return False
    
    async def exists(self, key: str) -> bool:
        """Açarın mövcudluğunu yoxla."""
        try:
            client = await self.get_client()
            return bool(await client.exists(key))
        except Exception as e:
            log.error(f"Redis exists error: {e}")
            return False
    
    async def increment(self, key: str, expire: int = 60) -> int:
        """Sayğacı artır."""
        try:
            client = await self.get_client()
            pipe = client.pipeline()
            pipe.incr(key)
            pipe.expire(key, expire)
            results = await pipe.execute()
            return results[0]
        except Exception as e:
            log.error(f"Redis increment error: {e}")
            return 0
    
    async def close(self):
        """Bağlantını bağla."""
        if self._client:
            await self._client.close()

cache = RedisCache()
