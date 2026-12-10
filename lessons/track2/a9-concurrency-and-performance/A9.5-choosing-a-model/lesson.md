# Choosing a model

A decision rubric for I/O-bound, CPU-bound and mixed work.

## Idea

Choosing a concurrency model starts with one question: **what is the program waiting for?** If it mostly waits on the network, disk or a database, it is **I/O-bound**; if it keeps a CPU core busy calculating, it is **CPU-bound**. Profile or simply watch CPU usage: a slow program at 5% CPU is waiting; one at 100% of a core is computing.

For **I/O-bound** work, threads and asyncio both overlap the waiting. **Threads** fit when you use ordinary blocking libraries (`requests`, database drivers) and need tens to a few hundred concurrent operations; the code stays familiar. **asyncio** fits when you need thousands of concurrent connections, fine-grained control (timeouts, cancellation, back-pressure), or you are already in an async framework; it requires async libraries throughout. For **CPU-bound** pure-Python work, use **processes**, or move the hot loop into a library that releases the GIL (NumPy, compiled extensions).

**Mixed** workloads combine them: an asyncio program can push blocking calls to threads with `asyncio.to_thread` and CPU work to a process pool with `loop.run_in_executor`. And often the best answer is none of these: a better algorithm, caching, batching requests, or doing less work beats adding concurrency, which always adds complexity.

## How

- Low CPU while slow → I/O-bound; one core at 100% → CPU-bound.
- I/O-bound with blocking libraries → `ThreadPoolExecutor`.
- Many connections, async libraries, need for cancellation → asyncio.
- CPU-bound Python → `ProcessPoolExecutor` or NumPy/compiled code.
- Mixed → asyncio plus `to_thread` / `run_in_executor`.
- First try the cheaper wins: algorithms, caching, batching.

## Common mistakes

**Choosing a model before diagnosing the bottleneck.** Measure CPU use first.

**asyncio with blocking libraries.** You get the complexity without the concurrency.

**Adding concurrency when a better algorithm would do.** Concurrency multiplies complexity; try simpler wins first.

## Key points

- Ask what the program waits for: I/O or CPU.
- I/O-bound: threads (blocking libraries) or asyncio (many connections, async libraries).
- CPU-bound: processes or GIL-releasing libraries.
- Mix with `to_thread` and `run_in_executor`; try algorithms and caching first.
