import asyncio
import httpx
import time

class KeepAlivePinger:
    def __init__(self, endpoint: str, interval_minutes: int):
        self.endpoint = endpoint
        self.interval_seconds = interval_minutes * 60
        self._is_running = False
        self._task = None

    async def _ping(self):
        while self._is_running:
            try:
                async with httpx.AsyncClient() as client:
                    response = await client.get(self.endpoint)
                    print(f"Keep-alive ping sent to {self.endpoint}, status: {response.status_code}")
            except httpx.RequestError as e:
                print(f"Keep-alive ping failed: {e}")
            await asyncio.sleep(self.interval_seconds)

    async def start(self):
        if not self._is_running:
            self._is_running = True
            self._task = asyncio.create_task(self._ping())

    async def stop(self):
        if self._is_running:
            self._is_running = False
            if self._task:
                self._task.cancel()
                try:
                    await self._task
                except asyncio.CancelledError:
                    pass

    def is_running(self) -> bool:
        return self._is_running