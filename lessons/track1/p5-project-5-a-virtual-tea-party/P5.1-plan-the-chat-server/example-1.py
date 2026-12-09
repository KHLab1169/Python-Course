import asyncio

async def brew(drink, seconds):
    print(f"start {drink}")
    await asyncio.sleep(seconds)
    print(f"{drink} ready")
    return drink

async def main():
    loop = asyncio.get_running_loop()
    start = loop.time()
    done = await asyncio.gather(brew("tea", 0.3), brew("coffee", 0.1), brew("soup", 0.2))
    print(done, "all together in under 0.5 s:", loop.time() - start < 0.5)

asyncio.run(main())