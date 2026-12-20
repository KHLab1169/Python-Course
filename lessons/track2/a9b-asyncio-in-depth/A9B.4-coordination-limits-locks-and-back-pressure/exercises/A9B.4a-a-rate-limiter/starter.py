import asyncio
from collections import deque


class RateLimiter:
    def __init__(self, calls, per):
        self.calls = calls
        self.per = per

    async def wait(self):
        pass
