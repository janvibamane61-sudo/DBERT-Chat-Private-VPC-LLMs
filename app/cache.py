
import time
from typing import Any, Callable


class CacheAside:
    """Simple in-memory cache-aside implementation."""

    def __init__(self, ttl_seconds: float = 30):
        self._cache: dict[str, tuple[Any, float]] = {}
        self.ttl_seconds = ttl_seconds

    def get(self, key: str, loader: Callable[[], Any]) -> Any:
        """Return cached data or load it from the source."""
        now = time.monotonic()

        entry = self._cache.get(key)

        if entry is not None:
            value, expires_at = entry

            if now < expires_at:
                return value

            del self._cache[key]

        value = loader()
        self._cache[key] = (value, now + self.ttl_seconds)
        return value

    def invalidate(self, key: str) -> None:
        """Remove one cached item."""
        self._cache.pop(key, None)

    def clear(self) -> None:
        """Remove all cached items."""
        self._cache.clear()

    def size(self) -> int:
        """Return the number of cached entries."""
        return len(self._cache)
