# Examples for A14.3

## Worked example: A model of the GIL: why threads help with waiting but not with computing

This is a step-by-step model of CPython rather than a stopwatch, so it gives the same numbers on every machine and runs in the browser, whose Python cannot start threads. While a thread waits it needs no lock, so four waits overlap; computing needs the GIL, so four threads take turns and take as long as one by one. Processes each have their own interpreter and GIL. Mixed work shows the usual web-server case: threads still help, because most of the time is spent waiting. Real processes also pay to start up and to pickle data, which the model leaves out; worked example 2 measures the real thing on your computer.

## Example 1: A CPU-bound job on four processes

Four chunks, one per worker, keep the pickling cost tiny compared with the work, so the speed-up is close to the number of cores (never quite equal: starting processes and the uneven chunks cost something). The browser runs Python in a single thread, so try this on your computer; your timings will differ.

## Example 2: Choosing a pool with a stand-in for tests

Because `word_counts` only relies on `pool.map`, it runs with a `ThreadPoolExecutor`, a `ProcessPoolExecutor` or this stand-in, which makes tests fast and deterministic. (A real process pool could not pickle the lambda; with processes, pass a module-level function instead.)
