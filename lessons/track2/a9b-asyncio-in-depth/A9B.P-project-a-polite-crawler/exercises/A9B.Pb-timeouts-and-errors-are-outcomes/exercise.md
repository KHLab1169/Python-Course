# Timeouts and errors are outcomes

Write async def crawl_report(start, fetch, limit=3, timeout=5). It crawls like crawl from the previous step (each page once, at most limit fetches at a time), but real sites misbehave: some pages never answer and some raise an error.

Give each fetch at most timeout seconds. Return a dictionary with an outcome for every page you tried: "ok" if the fetch worked, "timeout" if it took too long, "error" if it raised an exception. A failed page has no links to follow, and it must not stop the rest of the crawl.

## Hints

- Start from your crawl, and keep a report dictionary next to seen.
- Around the fetch: try: async with asyncio.timeout(timeout): links = await fetch(url).
- Catch TimeoutError first and record "timeout", then Exception and record "error"; return from visit in both cases. Record "ok" before following the links.

## Explanation

Inside a TaskGroup, an exception that escapes a task cancels every other task, so one bad page would end the crawl. Catching the failure inside the task and recording it turns it into data, and the crawl goes on. The order of the except clauses matters: TimeoutError is itself an Exception, so it has to be caught first to get its own outcome.
