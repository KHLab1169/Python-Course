import asyncio


async def crawl(start, fetch, limit=3):
    seen = {start}
    slots = asyncio.Semaphore(limit)

    async def links_of(url):
        async with slots:
            return await fetch(url)

    for link in await links_of(start):
        seen.add(link)
    return seen
