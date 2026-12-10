# Processes for CPU-bound work

multiprocessing, ProcessPoolExecutor, pickling and the cost of starting workers.

## Idea

For **CPU-bound** work (number crunching, image processing, parsing big files) in pure Python, the way past the GIL is **multiple processes**. Each process has its own interpreter and its own GIL, so on a machine with several cores they truly run in parallel. `concurrent.futures.ProcessPoolExecutor` offers the same interface as the thread pool: `submit`, `map`, `as_completed`.

Processes do not share memory, so arguments and results are **pickled** (serialised), sent to the worker, and pickled back. That has consequences. The function and its arguments must be picklable: top-level functions work, lambdas and nested functions do not. Sending large data back and forth costs time, so give each worker a substantial chunk of work (use `chunksize` with `map`) and return small results.

Starting workers is not free either: a fresh interpreter must start and import your module. On Windows and macOS the default start method is **spawn**, which re-imports your main script in each worker, which is why process code **must** sit under `if __name__ == "__main__":`; otherwise every worker would start more workers. For small or quick tasks, the overhead can exceed the gain, so measure.

## How

- `with ProcessPoolExecutor() as ex: results = list(ex.map(work, items, chunksize=100))`.
- Workers default to the number of CPU cores (`os.cpu_count()`).
- Only top-level, picklable functions and arguments; no lambdas.
- Keep data transfer small; give each task real work.
- Always guard the entry point with `if __name__ == "__main__":`.
- Measure: process start-up and pickling can outweigh the speed-up for small jobs.

## Common mistakes

**Missing the `__main__` guard.** On spawn platforms, workers re-run your script and fail or multiply.

**Lambdas or nested functions as tasks.** They cannot be pickled. Use top-level functions.

**Processes for tiny tasks.** Start-up and pickling dominate. Batch work with `chunksize` or stay serial.

## Key points

- Processes sidestep the GIL: one interpreter per core.
- Arguments and results are pickled: keep them small and picklable.
- Guard the entry point with `if __name__ == "__main__":`.
- Worth it for substantial CPU work; measure the overhead.
