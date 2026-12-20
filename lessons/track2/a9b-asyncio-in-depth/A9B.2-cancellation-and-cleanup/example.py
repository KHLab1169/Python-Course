import asyncio


async def download():
    try:
        print("downloading...")
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print("cancelled while waiting")
        raise  # let it through, or the task can't stop
    finally:
        print("closing the connection")


async def main():
    task = asyncio.create_task(download())
    await asyncio.sleep(0.01)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("main: the task was cancelled:", task.cancelled())


asyncio.run(main())
