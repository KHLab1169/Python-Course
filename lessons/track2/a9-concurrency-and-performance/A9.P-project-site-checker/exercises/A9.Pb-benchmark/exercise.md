# Benchmark

Run each against 100 URLs and tabulate the results.

## Hints

- Build a fixed list of 100 URLs with a seeded random generator, including a few failures and one URL that times out, so every version gets identical work.
- Time each checker's whole run with time.perf_counter, and assert that their outcome lists match before reporting any numbers.
- Print one table: version, total seconds, speedup against sequential, and median seconds per URL.

## Explanation

Seeding the generator makes the run repeatable, and the equality check guarantees the versions did the same job. Showing both total time and median time per URL reveals the tradeoff: each request takes slightly longer under concurrency, but they overlap, so the total drops by 4-5x. The timeout URL sets a floor of 1 s on the concurrent runs, so lowering the timeout would help more than adding workers. Times vary by machine.

## Checklist

- Run each against 100 URLs and tabulate the results
- The URL list is seeded, so every run and every version gets the same work
- The outcomes are checked to be identical before any time is reported
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
