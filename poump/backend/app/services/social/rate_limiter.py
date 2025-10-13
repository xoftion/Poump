import time
from fastapi import Request, HTTPException

class FacebookRateLimiter:
    def __init__(self, limit: int = 200):
        self.limit = limit
        self.requests = []

    def _cleanup(self):
        now = time.time()
        self.requests = [req for req in self.requests if now - req < 3600]

    async def __call__(self, request: Request):
        self._cleanup()
        if len(self.requests) >= self.limit:
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
        self.requests.append(time.time())

# This is a simplified in-memory rate limiter.
# For a production environment, a more robust solution using Redis would be better.
rate_limiter = FacebookRateLimiter(limit=200)