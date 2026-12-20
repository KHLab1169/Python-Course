import asyncio


async def crawl(start, fetch, limit=3):
    """Visit every page reachable from start once, with at most `limit` fetches at a time.
    await fetch(url) returns the list of links on that page. Returns the set of URLs visited."""
    seen = {start}
    slots = asyncio.Semaphore(limit)

    async def visit(url, tg):
        async with slots:
            links = await fetch(url)
        for link in links:
            if link not in seen:
                seen.add(link)  # mark it before any await, so nobody schedules it twice
                tg.create_task(visit(link, tg))

    async with asyncio.TaskGroup() as tg:
        tg.create_task(visit(start, tg))
    return seen


async def main():
    site = {"/": ["/a", "/b"], "/a": ["/b", "/"], "/b": ["/c"], "/c": []}

    async def fetch(url):
        await asyncio.sleep(0.01)
        return site[url]

    print(sorted(await crawl("/", fetch, limit=2)))


if __name__ == "__main__":
    asyncio.run(main())
