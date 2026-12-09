# Project: site checker

One problem, three concurrency models.

## Idea

The project is a **site checker**: given a list of URLs, report each one's status code and response time, and flag the slow and the broken ones. It is the perfect problem to compare **three concurrency models** on the same task, because it is I/O-bound with a clear measure of success.

Build it three times behind one interface, `check_all(urls) -> list[Result]`. Version one is **sequential**: a plain loop, the baseline and the reference for correctness. Version two uses a **thread pool** with a blocking HTTP client. Version three uses **asyncio** with a semaphore (and an async client such as `httpx.AsyncClient` in real use). All three must return identical results for the same input, which your tests can check.

Then **benchmark** honestly: run each version several times against the same targets, report the minimum and median, and vary the number of URLs and the concurrency limit. Develop against a **local test server** with artificial delays and failures, both to make results repeatable and to avoid hammering real websites. Write up what you found in the README: when each model won, and why.

## How

- A `Result` dataclass: url, status (or error), elapsed seconds.
- Same signature for all versions; a test asserts they agree.
- Every request gets a timeout; failures become results, never crashes.
- Limit concurrency (pool size or semaphore) and make it a command-line option.
- Benchmark with repeats; report min and median; test against a local server with delays.

## Common mistakes

**Benchmarking against live websites.** Results vary and you may get blocked. Use a local server with delays.

**Versions that disagree.** Then the benchmark compares different work. Test that results are identical.

**One run per configuration.** Report the minimum and median of several runs.

## Key points

- One interface, three implementations: sequential, threads, asyncio.
- Tests guarantee they return identical results.
- Timeouts and error results keep the checker robust.
- Benchmark repeatably against a local server, and write up the findings.
