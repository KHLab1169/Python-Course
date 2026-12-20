import asyncio


async def all_items(fetch_page):
    """Yield every item from pages 1, 2, 3, ... and stop at the first empty page. Fetch lazily."""
    number = 2
    while True:
        page = await fetch_page(number)
        if not page:
            return
        for item in page:
            yield item
        number += 1


async def main():
    pages = {1: ["a", "b"], 2: ["c"]}

    async def fetch_page(number):
        await asyncio.sleep(0.01)
        return pages.get(number, [])

    print([item async for item in all_items(fetch_page)])


if __name__ == "__main__":
    asyncio.run(main())
