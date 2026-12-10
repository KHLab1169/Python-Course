import time
from functools import cache


def fib_slow(n):
    return n if n < 2 else fib_slow(n - 1) + fib_slow(n - 2)


@cache
def fib_fast(n):
    return n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)


def timeit_once(func, n):
    start = time.perf_counter()
    result = func(n)
    return result, time.perf_counter() - start


if __name__ == "__main__":
    n = 27
    r1, t1 = timeit_once(fib_slow, n)
    r2, t2 = timeit_once(fib_fast, n)
    assert r1 == r2 == 196418
    print(f"plain:  {t1 * 1000:8.2f} ms")
    print(f"cached: {t2 * 1000:8.2f} ms")
    print(f"speedup: about {t1 / t2:,.0f}x")
    print(fib_fast.cache_info())
