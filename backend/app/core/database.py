"""
Redis database connection and utilities
"""
import redis.asyncio as redis
from redis.asyncio import ConnectionPool

from app.core.config import settings

# Global Redis connection pool
redis_pool: ConnectionPool | None = None


async def get_redis() -> redis.Redis:
    """
    Get Redis connection from pool
    """
    global redis_pool

    if redis_pool is None:
        redis_pool = ConnectionPool.from_url(
            settings.REDIS_URL,
            password=settings.REDIS_PASSWORD,
            decode_responses=True,
            max_connections=10,
        )

    return redis.Redis(connection_pool=redis_pool)


async def close_redis():
    """
    Close Redis connection pool
    """
    global redis_pool

    if redis_pool:
        redis_pool.disconnect()
        redis_pool = None


async def redis_health_check() -> bool:
    """
    Check if Redis connection is healthy
    """
    try:
        r = await get_redis()
        await r.ping()
        return True
    except Exception:
        return False
