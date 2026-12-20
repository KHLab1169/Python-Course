import asyncio


class Background:
    def __init__(self):
        self.tasks = set()

    def spawn(self, coro):
        return asyncio.create_task(coro)

    async def drain(self):
        while self.tasks:
            await asyncio.gather(*self.tasks, return_exceptions=True)
