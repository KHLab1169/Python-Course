import asyncio


async def take_turns(names, steps):
    """Run one task per name; each records "name:step" for every step, giving the others a turn in between."""
    log = []

    async def runner(name):
        for step in range(steps + 1):
            log.append(f"{name}:{step}")
            await asyncio.sleep(0)  # back of the queue: the others go next

    async with asyncio.TaskGroup() as tg:
        for name in names:
            tg.create_task(runner(name))
    return log


if __name__ == "__main__":
    print(asyncio.run(take_turns(["a", "b", "c"], 2)))
