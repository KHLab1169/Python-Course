import asyncio


async def crawl(start, fetch, limit=3):
    seen = set()
    slots = asyncio.Semaphore(limit)

    async def visit(url, tg):
        async with slots:
            links = await fetch(url)
        seen.add(url)
        for link in links:
            if link not in seen:
                tg.create_task(visit(link, tg))

    async with asyncio.TaskGroup() as tg:
        tg.create_task(visit(start, tg))
    return seen
