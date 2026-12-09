# Threads and the GIL

Threads, ThreadPoolExecutor, locks, race conditions and what the GIL does and does not do.

## Idea

A **thread** is an independent path of execution inside one process; all threads share the same memory. Python threads are real operating-system threads, but in standard CPython the **GIL** allows only one of them to execute Python bytecode at a time. The GIL is released whenever a thread waits on I/O (network, disk, `time.sleep`), so threads are excellent for **I/O-bound** work: fifty downloads that each spend most of their time waiting finish in roughly the time of the slowest one. For **CPU-bound** pure-Python work they bring no speed-up (use processes, next lesson).

`concurrent.futures.ThreadPoolExecutor` is the comfortable interface: submit work, get **futures** back, collect results with `executor.map` or `as_completed`. A pool caps the number of threads, which also protects servers you are calling.

Shared memory brings **race conditions**: when two threads read-modify-write the same data, updates can be lost, because a thread can be paused between reading and writing. Protect shared state with a `threading.Lock` (`with lock:`), or better, avoid sharing: have each task return its result and combine results in the main thread, or pass work through a `queue.Queue`, which is thread-safe.

## How

- `with ThreadPoolExecutor(max_workers=8) as ex: results = list(ex.map(fetch, urls))`.
- `as_completed(futures)` yields futures as they finish; `future.result()` re-raises errors.
- Threads help when tasks wait (network, disk); not for pure-Python CPU work.
- Protect shared mutable state with `lock = threading.Lock()` and `with lock:`.
- Prefer returning results over mutating shared data; `queue.Queue` for producer/consumer.

## Common mistakes

**Threads for CPU-heavy Python code.** The GIL serialises it. Use processes.

**Unprotected shared counters or lists.** Updates get lost or corrupted. Lock, or return results instead.

**Unlimited threads.** Thousands of threads waste memory and overload servers. Use a pool with `max_workers`.

## Key points

- Threads share memory; the GIL lets one run Python bytecode at a time but is released while waiting.
- Thread pools speed up I/O-bound work; collect results with futures.
- Shared mutable state needs locks, or better, no sharing.
- Errors inside tasks surface when you call `future.result()`.
