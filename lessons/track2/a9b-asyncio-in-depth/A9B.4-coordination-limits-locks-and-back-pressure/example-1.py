import asyncio

start = asyncio.Event()
limit = asyncio.Semaphore(2)
in_flight = 0
peak = 0


async def worker(n):
    global in_flight, peak
    await start.wait()  # everyone waits for the signal
    async with limit:  # at most two requests at once
        in_flight += 1
        peak = max(peak, in_flight)
        await asyncio.sleep(0.01)
        in_flight -= 1


async def main():
    async with asyncio.TaskGroup() as tg:
        for n in range(5):
            tg.create_task(worker(n))
        await asyncio.sleep(0.01)
        print("released")
        start.set()
    print("peak in flight:", peak)


asyncio.run(main())
