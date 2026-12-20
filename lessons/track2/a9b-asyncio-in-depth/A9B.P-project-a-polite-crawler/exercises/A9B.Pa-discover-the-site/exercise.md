# Discover the site

Write async def crawl(start, fetch, limit=3). await fetch(url) returns the list of links on the page at url. Starting from start, visit every page you can reach by following links, and return the set of URLs you visited.

- Fetch each page exactly once, even when many pages link to it.
- Fetch pages concurrently, but never have more than limit fetches running at the same time.
- Return only when the whole site has been visited.

## Hints

- Keep a set seen, starting with {start}, and an asyncio.Semaphore(limit). Put async with slots: around each fetch only.
- Write async def visit(url, tg): fetch the links, then for each link not in seen, add it to seen and start tg.create_task(visit(link, tg)).
- Start the first visit inside async with asyncio.TaskGroup() as tg. The block waits for every task, including tasks created while it is waiting, so it ends when the crawl is done.

## Explanation

The TaskGroup is what makes an open-ended crawl structured: any task can add more tasks to it, and the async with block only ends when there are none left, so there is no need to count outstanding work yourself. Adding a link to seen before the next await is what prevents duplicates, because no other task can run in between. The semaphore wraps only the fetch, so tasks waiting for a slot hold nothing else.
