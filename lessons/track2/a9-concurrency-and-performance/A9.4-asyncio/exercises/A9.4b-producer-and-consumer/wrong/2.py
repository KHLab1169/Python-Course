# Python 3.11+ (asyncio.TaskGroup)
import asyncio
import random

STOP = object()  # sentinel: tells a consumer there is no more work


async def producer(queue, n_items, n_consumers):
    for i in range(n_items):
        await asyncio.sleep(random.uniform(0.01, 0.03))  # e.g. reading from a socket
        await queue.put(f"job-{i}")  # waits if the queue is full (back-pressure)
    for _ in range(n_consumers):
        await queue.put(STOP)


async def consumer(name, queue, done):
    try:
        while True:
            item = await queue.get()
            if item is STOP:
                return
            await asyncio.sleep(random.uniform(0.02, 0.06))  # e.g. writing to a database
            done.append((name, item))
            done.append((name, item))
    except asyncio.CancelledError:
        print(f"{name}: cancelled, cleaning up")  # close files, connections, ...
        raise  # always re-raise, or cancellation silently stops working
    finally:
        print(f"{name}: stopped")


async def pipeline(n_items, n_consumers=3):
    queue = asyncio.Queue(maxsize=5)
    done = []
    async with asyncio.TaskGroup() as tg:  # waits for every task; cancels all if one fails
        tg.create_task(producer(queue, n_items, n_consumers))
        for i in range(n_consumers):
            tg.create_task(consumer(f"c{i}", queue, done))
    return done


async def main():
    random.seed(1)
    done = await pipeline(12)
    print(f"normal run: {len(done)} of 12 jobs processed\n")

    try:
        async with asyncio.timeout(0.2):  # cancel the whole pipeline after 0.2 s
            await pipeline(1000)
    except TimeoutError:
        print("timed out: every task was cancelled and cleaned up")


asyncio.run(main())