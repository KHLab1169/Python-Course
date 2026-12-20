import asyncio


async def counter(name, steps):
    for step in range(steps):
        print(name, step)
        await asyncio.sleep(0)  # yield one turn to the other ready tasks


async def main():
    async with asyncio.TaskGroup() as tg:
        tg.create_task(counter("ping", 3))
        tg.create_task(counter("pong", 3))


asyncio.run(main())
