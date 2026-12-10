# Measure first

timeit, cProfile, reading a profile and the cost of common patterns.

## Idea

Before making code faster, find out where the time actually goes. Intuition is famously bad at this: the slow part is usually a surprise, and optimising the wrong part makes code more complicated for no gain. The workflow is always the same: **measure**, change one thing, measure again.

For a small snippet, `timeit` runs it many times and reports the total, which smooths out noise from other programs. Use `timeit.repeat` and take the **minimum** of several repeats: noise only ever makes code slower, so the fastest run is closest to the true cost. For a whole program, a **profiler** shows how time is spread across functions. `cProfile` records every call: `ncalls` (how many times), `tottime` (time inside the function itself) and `cumtime` (including everything it calls). Sort by `cumtime` to find the expensive branch of the call tree, then by `tottime` to find the function doing the actual work.

Knowing the cost of common patterns helps you read profiles. String building with `+=` in a loop, membership tests on lists, repeated attribute lookups in hot loops, recomputing the same value, and creating objects you throw away are frequent culprits; `"".join`, sets, local variables, caching and generators are the usual cures.

## How

- `timeit.timeit(stmt, setup, number=N)`; `min(timeit.repeat(..., repeat=5))` for a robust figure.
- From the shell: `python -m timeit -s "setup" "statement"`.
- Profile a program: `python -m cProfile -s cumulative app.py`.
- In code: `cProfile.Profile()`, `runcall(fn)`, then `pstats.Stats(p).sort_stats("cumulative").print_stats(10)`.
- `tottime` = own time; `cumtime` = own + callees.
- Change one thing at a time and re-measure; keep the simple version as a reference.

## Common mistakes

**Optimising without profiling.** You will likely speed up the wrong thing.

**Trusting one timing run.** Use `repeat` and the minimum.

**Reading only `cumtime`.** The parent functions look slow because of their children. Check `tottime` to find the real work.

## Key points

- Measure, change one thing, measure again.
- `timeit` for snippets (take the minimum of repeats), `cProfile` for programs.
- `cumtime` finds the expensive branch; `tottime` the function doing the work.
- Common fixes: sets for lookups, `join` for strings, caching, generators.
