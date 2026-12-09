# asyncio

async/await, tasks, gather, TaskGroup, timeouts, semaphores and queues.

## Idea

**asyncio** runs many I/O-bound tasks concurrently in a **single thread**. An `async def` function is a **coroutine**; calling it creates a coroutine object, and nothing runs until it is awaited or scheduled. At each `await` on something that waits (a network read, `asyncio.sleep`), the coroutine pauses and the **event loop** runs another one that is ready. Because switches only happen at `await`, there are no surprise interruptions mid-statement, so races are much rarer than with threads.

Concurrency comes from **tasks**. `asyncio.gather(a(), b(), c())` runs coroutines together and returns their results in order. `asyncio.TaskGroup` (3.11+) is the modern, safer form: tasks started in an `async with` block are all awaited at the end, and if one fails, the others are cancelled and the errors are raised together. `asyncio.timeout(2)` puts a deadline on anything.

To avoid overwhelming a server, limit concurrency with an `asyncio.Semaphore`. For pipelines, an `asyncio.Queue` connects producers and consumers. The one rule never to break: no blocking calls inside coroutines. `time.sleep`, `requests.get` or heavy computation freeze the whole loop; use async libraries (`httpx`, `aiohttp`) or push blocking work to a thread with `asyncio.to_thread`.

## How

- `async def f(): ...`; `await` inside; start with `asyncio.run(main())`.
- `await asyncio.gather(*coros)` or `async with asyncio.TaskGroup() as tg: tg.create_task(coro)`.
- `async with asyncio.timeout(seconds):` raises TimeoutError when exceeded.
- `sem = asyncio.Semaphore(5)`; `async with sem:` around the limited section.
- `asyncio.Queue` for producer/consumer pipelines.
- Never block: `await asyncio.sleep`, async HTTP clients, `await asyncio.to_thread(blocking_fn)`.

## Common mistakes

**Calling blocking functions in a coroutine** (`time.sleep`, `requests`). The whole loop freezes. Use async versions or `to_thread`.

**Forgetting `await`.** The coroutine never runs, and Python warns "coroutine was never awaited".

**Unlimited concurrency against a server.** You may be rate-limited or banned. Use a semaphore.

## Key points

- Coroutines pause at `await`, letting one thread juggle many waits.
- `gather` and `TaskGroup` run tasks concurrently; TaskGroup cancels siblings on failure.
- Timeouts, semaphores and queues control deadlines, load and flow.
- Never block the event loop.
