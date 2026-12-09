# Processes, threads and the GIL

Why the GIL means threads help with waiting but not with computing, how multiprocessing and ProcessPoolExecutor run Python on several cores, and how to split work into chunks for a pool.

## Idea

CPython has a **global interpreter lock (GIL)**: only one thread at a time runs Python bytecode in a process. Threads still help when the program is **waiting**, because a thread releases the GIL while it sleeps, reads a socket or waits for a disk, so many downloads or database queries overlap nicely. They do not help when the program is **computing** in pure Python, because the threads take turns on one core. (Python 3.13 added an optional free-threaded build without the GIL. It was experimental in 3.13 and is officially supported, but still optional, since 3.14, so most code you meet runs with the GIL.)

To compute on several cores, use **processes**. The `multiprocessing` module and the friendlier `concurrent.futures.ProcessPoolExecutor` start separate Python interpreters, each with its own GIL, and send them work. The price is communication: arguments and results are **pickled** and copied between processes, so each task should do much more work than it takes to send, which means a few big chunks rather than one tiny task per item. Functions sent to a pool must be importable (defined at module level, not lambdas), and the code that starts the pool must sit under `if __name__ == "__main__":`, because on Windows and macOS each worker imports your main module.

A quick guide: waiting on many slow things, use `asyncio` (thousands of connections in one thread) or a `ThreadPoolExecutor` (simple, works with blocking libraries such as requests); heavy pure-Python computing, use a `ProcessPoolExecutor`; heavy numeric work, use NumPy or similar libraries, which do the work in C and release the GIL themselves. The `executor.map` interface is the same for threads and processes, so passing the executor in as a parameter lets you switch, and lets tests pass a stand-in.

## How

- Waiting (network, disk): threads or asyncio. Computing in Python: processes.
- `with ProcessPoolExecutor() as pool: results = list(pool.map(fn, chunks))`, under `if __name__ == "__main__":`.
- Send few, large chunks: pickling every argument and result costs time; `map(..., chunksize=...)` helps.
- Pool functions must be defined at module level (no lambdas or nested functions).
- Accept the executor as a parameter so code can switch between threads, processes and a test stand-in.

## Common mistakes

**Threads for CPU-bound Python.** The GIL makes them take turns; use processes.

**One tiny task per item in a process pool.** Pickling dominates and the pool is slower than a loop; send chunks.

**Starting a pool without the `__main__` guard.** Workers re-import the module and try to start pools of their own.

**Lambdas in a process pool.** They cannot be pickled; define the function at module level.

## Key points

- The GIL lets one thread run Python bytecode at a time.
- Threads and asyncio help with waiting; processes help with computing.
- Process pools pickle data, so send few, large chunks.
- Pass the executor in to switch implementations and to test.
