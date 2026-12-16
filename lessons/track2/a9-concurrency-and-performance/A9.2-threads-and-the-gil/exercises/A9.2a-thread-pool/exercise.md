# Thread pool

Run 20 simulated I/O calls (sleep 0.5 s) sequentially and with ThreadPoolExecutor. Report the speedup.

## Hints

- Write one function that sleeps and returns a value, standing in for an HTTP call. Time a plain loop over 20 calls first.
- ThreadPoolExecutor(max_workers=...) used as a context manager waits for all work at the end. pool.map(fetch, range(20)) returns results in input order.
- Try several worker counts. With 5 workers, 20 calls run in 4 rounds, so expect roughly a 5x speedup; with 20 workers, all at once.

## Explanation

Sleeping threads release the GIL, so 20 waits overlap and the total time approaches one wait per round of workers: 20 calls with 5 workers take 4 rounds. This is why threads suit I/O-bound work. The demo uses 0.1 s instead of 0.5 s to keep runs short; the ratios are the same. Do not raise max_workers without limit: a real server you call may throttle or block you.

## Checklist

- Run 20 simulated I/O calls (sleep 0.5 s) sequentially and with ThreadPoolExecutor
- The threaded run returns the same results, in the same order, as the plain loop
- Several worker counts are tried, and the times match the number of rounds
- Report the speedup
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
