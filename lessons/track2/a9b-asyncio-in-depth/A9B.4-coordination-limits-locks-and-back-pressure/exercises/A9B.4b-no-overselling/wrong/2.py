import asyncio


class Stock:
    def __init__(self, count, service):
        self.count = count
        self.service = service
        self.lock = asyncio.Lock()

    async def reserve(self, n):
        if n > self.count:
            return False
        await self.service.confirm(n)
        async with self.lock:
            self.count -= n
        return True
