import asyncio


async def producer(queue):
    for n in range(5):
        await queue.put(n)  # waits while the queue is full
        print(f"put {n} (size {queue.qsize()})")
    await queue.put(None)


async def consumer(queue):
    while (item := await queue.get()) is not None:
        await asyncio.sleep(0.02)  # a slow consumer
        print(f"  got {item}")


async def main():
    queue = asyncio.Queue(maxsize=2)
    async with asyncio.TaskGroup() as tg:
        tg.create_task(producer(queue))
        tg.create_task(consumer(queue))


asyncio.run(main())
