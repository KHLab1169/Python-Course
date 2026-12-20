import asyncio


class RateLimiter:
    def __init__(self, calls, per):
        self.gap = per / calls
        self.next = None
        self.lock = asyncio.Lock()

    async def wait(self):
        async with self.lock:
            loop = asyncio.get_running_loop()
            now = loop.time()
            if self.next is not None and now < self.next:
                await asyncio.sleep(self.next - now)
            self.next = loop.time() + self.gap
