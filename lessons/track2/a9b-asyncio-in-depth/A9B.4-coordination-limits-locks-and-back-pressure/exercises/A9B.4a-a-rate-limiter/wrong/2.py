import asyncio


class RateLimiter:
    def __init__(self, calls, per):
        self.calls = calls
        self.per = per
        self.slots = asyncio.Semaphore(calls)

    async def wait(self):
        await self.slots.acquire()
        asyncio.get_running_loop().call_later(0, self.slots.release)
