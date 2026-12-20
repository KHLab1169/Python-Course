import asyncio


async def take_turns(names, steps):
    log = []

    async def runner(name):
        for step in range(steps):
            log.append(f"{name}:{step}")
            await asyncio.sleep(0)

    for name in names:
        await runner(name)
    return log
