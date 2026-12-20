import asyncio


async def all_items(fetch_page):
    everything = []
    number = 1
    while page := await fetch_page(number):
        everything.extend(page)
        number += 1
    for item in everything:
        yield item
