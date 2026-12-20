import asyncio


class Stock:
    def __init__(self, count, service):
        self.count = count
        self.service = service

    async def reserve(self, n):
        async with asyncio.Lock():
            if n > self.count:
                return False
            await self.service.confirm(n)
            self.count -= n
            return True
