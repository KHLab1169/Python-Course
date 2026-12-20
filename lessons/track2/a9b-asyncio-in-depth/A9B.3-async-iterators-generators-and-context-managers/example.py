import asyncio
import contextlib

PAGES = {1: ["a", "b", "c"], 2: ["d", "e", "f"], 3: ["g", "h"]}


async def fetch_page(number):
    print(f"  (fetching page {number})")
    await asyncio.sleep(0.01)  # a network round trip
    return PAGES.get(number, [])


async def all_items():
    number = 1
    try:
        while page := await fetch_page(number):
            for item in page:
                yield item
            number += 1
    finally:
        print("  (generator closed)")


async def main():
    async with contextlib.aclosing(all_items()) as items:
        async for count, item in aenumerate(items):
            print(item)
            if count == 4:
                break
    print("done")


async def aenumerate(source):
    count = 0
    async for item in source:
        yield count, item
        count += 1


asyncio.run(main())
