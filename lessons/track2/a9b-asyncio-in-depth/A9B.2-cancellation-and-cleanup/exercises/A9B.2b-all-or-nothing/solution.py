import asyncio


async def all_or_nothing(jobs):
    """Run every job at once and return their results in order. If any job fails, the others are
    cancelled and a single ExceptionGroup with every failure is raised."""
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(job()) for job in jobs]
    return [task.result() for task in tasks]


async def main():
    async def job(n):
        await asyncio.sleep(0.01 * n)
        return n * n

    print(await all_or_nothing([lambda n=n: job(n) for n in range(4)]))


if __name__ == "__main__":
    asyncio.run(main())
