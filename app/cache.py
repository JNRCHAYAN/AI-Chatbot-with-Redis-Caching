
import os
import json
import redis
from typing import Optional

REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')

class RedisCache:
    def __init__(self, url: str = REDIS_URL):
        try:
            self.client = redis.from_url(url, decode_responses=True)
            # simple ping to verify connection; if fails, keep client None
            self.client.ping()
        except Exception:
            self.client = None

    def _key(self, query: str) -> str:
        return f"chat:cache:" + query.strip().lower()

    def get(self, query: str) -> Optional[str]:
        if not self.client:
            return None
        val = self.client.get(self._key(query))
        return val

    def set(self, query: str, response: str, ttl: int = 600):
        if not self.client:
            return
        # store as plain string
        self.client.set(self._key(query), response, ex=ttl)

