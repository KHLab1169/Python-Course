import asyncio
from collections import deque


class RateLimiter:
    def __init__(self, calls, per):
        self.calls = calls
        self.per = per
        self.starts = deque()

    async def wait(self):
        loop = asyncio.get_running_loop()
        now = loop.time()
        while self.starts and now - self.starts[0] >= self.per:
            self.starts.popleft()
        if len(self.starts) >= self.calls:
            await asyncio.sleep(self.per - (now - self.starts[0]))
        self.starts.append(loop.time())
