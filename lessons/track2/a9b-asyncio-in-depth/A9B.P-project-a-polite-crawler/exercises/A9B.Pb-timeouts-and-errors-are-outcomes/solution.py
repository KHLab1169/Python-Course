import asyncio


async def crawl_report(start, fetch, limit=3, timeout=5):
    """Crawl like crawl(), but give each fetch `timeout` seconds and return {url: outcome},
    where outcome is "ok", "timeout" or "error". Links on failed pages can't be followed."""
    report = {}
    seen = {start}
    slots = asyncio.Semaphore(limit)

    async def visit(url, tg):
        async with slots:
            try:
                async with asyncio.timeout(timeout):
                    links = await fetch(url)
            except TimeoutError:
                report[url] = "timeout"
                return
            except Exception:
                report[url] = "error"
                return
        report[url] = "ok"
        for link in links:
            if link not in seen:
                seen.add(link)
                tg.create_task(visit(link, tg))

    async with asyncio.TaskGroup() as tg:
        tg.create_task(visit(start, tg))
    return report


async def main():
    site = {"/": ["/a", "/slow", "/gone"], "/a": []}

    async def fetch(url):
        await asyncio.sleep(10 if url == "/slow" else 0.01)
        if url not in site:
            raise ConnectionError(url)
        return site[url]

    print(await crawl_report("/", fetch, timeout=0.1))


if __name__ == "__main__":
    asyncio.run(main())
