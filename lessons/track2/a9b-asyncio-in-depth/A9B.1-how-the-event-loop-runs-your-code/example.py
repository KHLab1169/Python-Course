import asyncio


async def worker(name):
    print(f"{name}: started")
    await asyncio.sleep(0.01)  # a real wait: the task gives the loop back here
    print(f"{name}: finished")


async def main():
    first = asyncio.create_task(worker("A"))  # scheduled, not started
    second = asyncio.create_task(worker("B"))
    print("main: tasks created")
    await asyncio.sleep(0.05)  # main waits, so the loop runs A and B
    await worker("C")  # a plain await runs the coroutine in main's own flow
    print("main: done", first.done(), second.done())


asyncio.run(main())
