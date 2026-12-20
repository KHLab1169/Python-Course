import asyncio


class Background:
    def __init__(self):
        self.tasks = set()

    def spawn(self, coro):
        pass

    async def drain(self):
        pass
