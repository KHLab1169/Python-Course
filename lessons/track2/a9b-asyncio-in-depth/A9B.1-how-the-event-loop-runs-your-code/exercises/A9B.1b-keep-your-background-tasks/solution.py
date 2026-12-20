import asyncio


class Background:
    """Starts background tasks and keeps a strong reference to each one until it has finished."""

    def __init__(self):
        self.tasks = set()

    def spawn(self, coro):
        task = asyncio.create_task(coro)
        self.tasks.add(task)
        task.add_done_callback(self.tasks.discard)  # forget it once it has finished
        return task

    async def drain(self):
        """Wait until every task started so far, and any it starts in turn, has finished."""
        while self.tasks:
            await asyncio.gather(*self.tasks, return_exceptions=True)


async def main():
    jobs = Background()

    async def job(n):
        await asyncio.sleep(0.01 * n)
        return n

    for n in range(3):
        jobs.spawn(job(n))
    print("running:", len(jobs.tasks))
    await jobs.drain()
    print("running:", len(jobs.tasks))


if __name__ == "__main__":
    asyncio.run(main())
