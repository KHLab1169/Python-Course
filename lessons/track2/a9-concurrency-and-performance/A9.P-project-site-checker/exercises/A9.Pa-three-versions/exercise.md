# Three versions

Build the same URL checker sequentially, with threads and with asyncio.

## Hints

- Give all three versions the same input and output: a list of URLs in, a list of (url, outcome, seconds) out, in input order. That makes them interchangeable and comparable.
- Write the single-URL check once with requests for the sequential and threaded versions. The async version needs its own coroutine with httpx and a Semaphore.
- Catch timeouts and connection errors in every version and turn them into an outcome string. Test against a local http.server with fast, slow, failing and hanging paths.

## Explanation

A shared interface lets the benchmark swap versions freely and assert that all three report identical outcomes, which is how you know a speedup is not hiding lost requests. The threaded version reuses the sequential check function unchanged, which shows how cheap threads are to adopt. The test server's request_queue_size is raised because asyncio opens many connections at once and the default backlog of 5 drops some of them.

## Checklist

- Build the same URL checker sequentially, with threads and with asyncio
- All three versions take the same list and return (url, outcome, seconds) in input order
- Timeouts and errors are outcomes, not crashes
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
