import asyncio


async def all_or_nothing(jobs):
    results = []

    async def keep(job):
        results.append(await job())

    async with asyncio.TaskGroup() as tg:
        for job in jobs:
            tg.create_task(keep(job))
    return results
