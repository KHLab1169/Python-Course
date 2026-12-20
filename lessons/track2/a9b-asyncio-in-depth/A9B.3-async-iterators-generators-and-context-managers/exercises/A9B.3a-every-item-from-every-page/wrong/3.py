import asyncio


async def all_items(fetch_page):
    for number in range(1, 4):
        for item in await fetch_page(number):
            yield item
