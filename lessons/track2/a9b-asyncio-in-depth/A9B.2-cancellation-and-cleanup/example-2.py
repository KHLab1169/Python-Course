import asyncio


async def save(record):
    await asyncio.sleep(0.1)
    print("saved", record)


async def main():
    saving = asyncio.create_task(save("order 42"))
    try:
        async with asyncio.timeout(0.05):
            await asyncio.shield(saving)  # our wait is cancelled, the save is not
    except TimeoutError:
        print("stopped waiting; the save goes on")
    await saving


asyncio.run(main())
