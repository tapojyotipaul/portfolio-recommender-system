"""Caching utilities for performance optimization."""

import hashlib
import json
from typing import Any, Dict, Optional, Callable
from datetime import datetime, timedelta
from functools import wraps

from src.config import settings


class Cache:
    """Simple in-memory cache with TTL support."""

    def __init__(self, ttl_seconds: int = 300):
        """Initialize cache.

        Args:
            ttl_seconds: Time to live for cache entries in seconds
        """
        self.ttl = ttl_seconds
        self.store: Dict[str, tuple] = {}  # (value, timestamp)

    def _generate_key(self, *args, **kwargs) -> str:
        """Generate cache key from arguments."""
        key_data = json.dumps(
            {"args": str(args), "kwargs": str(sorted(kwargs.items()))},
            sort_keys=True,
        )
        return hashlib.md5(key_data.encode()).hexdigest()

    def get(self, key: str) -> Optional[Any]:
        """Get value from cache.

        Args:
            key: Cache key

        Returns:
            Cached value or None if expired/missing
        """
        if key not in self.store:
            return None

        value, timestamp = self.store[key]
        if datetime.now() - timestamp > timedelta(seconds=self.ttl):
            del self.store[key]
            return None

        return value

    def set(self, key: str, value: Any) -> None:
        """Set value in cache.

        Args:
            key: Cache key
            value: Value to cache
        """
        self.store[key] = (value, datetime.now())

    def clear(self) -> None:
        """Clear all cache entries."""
        self.store.clear()

    def size(self) -> int:
        """Get cache size."""
        return len(self.store)


# Global cache instance
_cache = Cache(ttl_seconds=settings.CACHE_TTL_SECONDS)


def cached(ttl_seconds: Optional[int] = None) -> Callable:
    """Decorator for caching function results.

    Args:
        ttl_seconds: Optional TTL override

    Returns:
        Decorated function with caching
    """

    def decorator(func: Callable) -> Callable:
        cache = Cache(ttl_seconds=ttl_seconds or settings.CACHE_TTL_SECONDS)

        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            # Only cache if enabled
            if not settings.CACHE_ENABLED:
                return func(*args, **kwargs)

            key = cache._generate_key(*args, **kwargs)
            result = cache.get(key)

            if result is not None:
                return result

            result = func(*args, **kwargs)
            cache.set(key, result)
            return result

        return wrapper

    return decorator


def clear_cache() -> None:
    """Clear global cache."""
    _cache.clear()


def get_cache() -> Cache:
    """Get global cache instance."""
    return _cache
