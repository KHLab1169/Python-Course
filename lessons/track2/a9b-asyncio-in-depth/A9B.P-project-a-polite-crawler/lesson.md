# Project: a polite crawler

A concurrent web crawler that finds every page of a site once, never has too many requests in flight, and turns timeouts and errors into a report instead of a crash.

## Idea

A crawler is the classic asyncio program: almost all its time is spent waiting for the network, and the amount of work isn't known in advance, because every page can link to new ones. That makes it a good test of everything in this module.

Build it in steps. First, **discover** the site: start from one URL, fetch it, follow its links, and keep going until there is nothing new, fetching each page exactly once and never running more than a set number of requests at a time. A TaskGroup owns the tasks, so new pages can start new tasks and the block still ends only when the whole site is done; a semaphore caps the requests; a set of seen URLs, updated before any await, stops duplicates.

Then make it **robust**: every request gets its own timeout, and a page that times out or fails gets an outcome in the report instead of bringing the crawl down. Finally, make it **real** and **polite**: an actual HTTP client, a rate limit as well as the concurrency limit, a look at `robots.txt`, and a command line.

The fetch function is passed in as a parameter. Your tests give it a fake site, a dictionary of pages and links with artificial delays, so the crawler is tested quickly and exactly, without touching the network.

## How

- `crawl(start, fetch, limit)`: a set of seen URLs, an `asyncio.Semaphore(limit)` around each fetch, and a TaskGroup in which each page starts tasks for its new links.
- Mark a URL as seen when you schedule it, not when you fetch it, so two pages linking to it don't both schedule it.
- Wrap each fetch in `asyncio.timeout(...)`; catch `TimeoutError` and `Exception` separately, and record an outcome for each.
- Take `fetch` as a parameter and test with a fake site; use `httpx.AsyncClient` only in the real program.
- Combine the semaphore with the `RateLimiter` from A9B.4, and read `robots.txt` with `urllib.robotparser`.

## Common mistakes

**Marking pages as seen after fetching them.** Two pages that link to the same URL both schedule it while it is being fetched, and it is crawled twice.

**Letting one bad page end the crawl.** An exception escaping a task makes the TaskGroup cancel everything. Turn failures into outcomes inside the task.

**No limits.** A site with a thousand links means a thousand simultaneous requests. Cap the concurrency and the rate.

**Testing against a live site.** It is slow, unrepeatable and impolite. Pass in a fake fetch.

## Key points

- A TaskGroup lets work discovered during the crawl join the same structured block.
- Seen-before-await, a semaphore and per-request timeouts make the crawl exact, bounded and robust.
- Failures are data: record them and carry on.
- Injecting fetch makes the whole crawler testable without a network.
