import asyncio

active = 0
peak = 0

async def fetch(name, seconds, sem):
    global active, peak
    async with sem:
        active += 1
        peak = max(peak, active)
        await asyncio.sleep(seconds)
        active -= 1
        return f"{name} ({seconds}s)"

async def main():
    sem = asyncio.Semaphore(3)
    loop = asyncio.get_running_loop()
    start = loop.time()
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(fetch(f"page{i}", 0.1, sem)) for i in range(9)]
    print([t.result() for t in tasks][:3], "...")
    print("never more than 3 at once:", peak, "| took about 3 rounds:", 0.25 < loop.time() - start < 0.5)

    try:
        async with asyncio.timeout(0.15):
            await fetch("slow", 1.0, sem)
    except TimeoutError:
        print("gave up on the slow page after 0.15 s")

asyncio.run(main())