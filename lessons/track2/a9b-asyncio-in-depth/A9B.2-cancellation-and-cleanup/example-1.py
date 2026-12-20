import asyncio


async def slow_call():
    await asyncio.sleep(5)


async def careful(name):
    try:
        await asyncio.sleep(5)
    finally:
        print(f"{name}: cleaned up")


async def broken():
    await asyncio.sleep(0.01)
    raise ValueError("bad data")


async def main():
    try:
        async with asyncio.timeout(0.1):
            await slow_call()
    except TimeoutError:
        print("the slow call timed out")

    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(careful("sibling"))
            tg.create_task(broken())
    except* ValueError as group:
        print("errors:", [str(error) for error in group.exceptions])


asyncio.run(main())
