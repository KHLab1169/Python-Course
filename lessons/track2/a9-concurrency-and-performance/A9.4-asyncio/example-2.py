import asyncio

async def producer(queue, n):
    for i in range(1, n + 1):
        await queue.put(i)
    await queue.put(None)                      # signal: no more work

async def consumer(queue, results):
    while (item := await queue.get()) is not None:
        await asyncio.sleep(0.01)              # pretend to process it
        results.append(item * item)

async def flaky(n):
    await asyncio.sleep(0.01 * n)
    if n == 2:
        raise ValueError(f"task {n} failed")
    return n

async def main():
    queue, results = asyncio.Queue(maxsize=2), []
    await asyncio.gather(producer(queue, 5), consumer(queue, results))
    print("squares:", results)

    try:
        async with asyncio.TaskGroup() as tg:
            for n in range(1, 4):
                tg.create_task(flaky(n))
    except* ValueError as group:
        print("TaskGroup raised:", [str(e) for e in group.exceptions])

asyncio.run(main())