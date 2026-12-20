import asyncio


class Stock:
    """Items in a warehouse. reserve() checks the count with the slow inventory service, then takes the items."""

    def __init__(self, count, service):
        self.count = count
        self.service = service  # await service.confirm(n) talks to the inventory system
        self.lock = asyncio.Lock()

    async def reserve(self, n):
        async with self.lock:  # check and take as one step
            if n > self.count:
                return False
            await self.service.confirm(n)
            self.count -= n
            return True


class SlowService:
    async def confirm(self, n):
        await asyncio.sleep(0.01)


async def main():
    stock = Stock(5, SlowService())
    results = await asyncio.gather(*(stock.reserve(2) for _ in range(4)))
    print(results, "left:", stock.count)


if __name__ == "__main__":
    asyncio.run(main())
