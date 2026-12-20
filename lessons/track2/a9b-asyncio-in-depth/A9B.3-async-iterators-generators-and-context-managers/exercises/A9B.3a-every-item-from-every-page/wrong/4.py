import asyncio


async def all_items(fetch_page):
    number = 1
    page = await fetch_page(number)
    while page:
        upcoming = await fetch_page(number + 1)
        for item in page:
            yield item
        number += 1
        page = upcoming
