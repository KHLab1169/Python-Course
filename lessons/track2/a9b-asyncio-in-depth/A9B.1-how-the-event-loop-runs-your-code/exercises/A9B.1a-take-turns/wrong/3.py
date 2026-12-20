import asyncio

log = []


async def take_turns(names, steps):
    async def runner(name):
        for step in range(steps):
            log.append(f"{name}:{step}")
            await asyncio.sleep(0)

    async with asyncio.TaskGroup() as tg:
        for name in names:
            tg.create_task(runner(name))
    return log
