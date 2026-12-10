import asyncio
import time


async def brew(drink, seconds):
    print(f"start {drink}")
    await asyncio.sleep(seconds)  # await hands control back to the event loop
    print(f"done  {drink}")
    return drink


async def main():
    start = time.perf_counter()
    # gather runs the coroutines concurrently and returns results in argument order
    drinks = await asyncio.gather(brew("tea", 0.3), brew("coffee", 0.2), brew("cocoa", 0.1))
    print(drinks, f"in {time.perf_counter() - start:.1f} s")  # about 0.3 s, not 0.6 s


asyncio.run(main())