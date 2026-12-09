# Memoize

Speed up recursive Fibonacci with functools.cache and show timings before and after.

## Hints

- Write the plain recursive fib(n) first and time it with time.perf_counter().
- Decorate a second copy with @functools.cache. It stores results by argument.
- Time both for the same n, around 27. The cached one computes each fib(k) only once.

## Explanation

Plain recursion recomputes the same subproblems over and over, so the work grows exponentially. @cache remembers each result, so fib(n) does about n additions. The cache never evicts entries: use lru_cache(maxsize=...) when inputs are unbounded.
