import asyncio


async def crawl(start, fetch, limit=3):
    seen = {start}
    todo = [start]
    while todo:
        url = todo.pop()
        for link in await fetch(url):
            if link not in seen:
                seen.add(link)
                todo.append(link)
    return seen
