import asyncio


async def crawl_report(start, fetch, limit=3, timeout=5):
    report = {}
    seen = {start}
    slots = asyncio.Semaphore(limit)

    async def visit(url, tg):
        async with slots:
            try:
                links = await fetch(url)
            except Exception:
                report[url] = "error"
                return
        report[url] = "ok"
        for link in links:
            if link not in seen:
                seen.add(link)
                tg.create_task(visit(link, tg))

    try:
        async with asyncio.timeout(timeout * 3):
            async with asyncio.TaskGroup() as tg:
                tg.create_task(visit(start, tg))
    except TimeoutError:
        pass
    return report
