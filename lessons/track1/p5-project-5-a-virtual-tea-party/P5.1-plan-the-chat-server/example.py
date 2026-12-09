import asyncio


async def brew(drink, seconds):
    print(f"Start {drink}")
    await asyncio.sleep(seconds)          # wait without blocking the others
    print(f"{drink} ready after {seconds}s")
    return drink


async def main():
    done = await asyncio.gather(brew("tea", 0.3), brew("coffee", 0.1), brew("cocoa", 0.2))
    print("Served:", done)


asyncio.run(main())
