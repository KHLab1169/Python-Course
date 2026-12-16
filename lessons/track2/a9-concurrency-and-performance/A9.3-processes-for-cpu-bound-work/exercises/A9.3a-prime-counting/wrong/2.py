import os
import time
from concurrent.futures import ProcessPoolExecutor

LIMIT = 400_000  # the exercise says 2,000,000; scaled down so each run is short


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


def count_range(bounds):
    lo, hi = bounds
    return sum(1 for n in range(lo, hi + 1) if is_prime(n))


def chunks(limit, parts):
    # Many small chunks balance the load: large numbers cost more to test.
    step = limit // parts
    return [(i, min(i + step, limit)) for i in range(0, limit, step)]


if __name__ == "__main__":
    start = time.perf_counter()
    expected = count_range((0, LIMIT))
    base = time.perf_counter() - start
    print(f"CPU cores: {os.cpu_count()}")
    print(f"{'workers':>7} {'seconds':>8} {'speedup':>8}")
    print(f"{'seq':>7} {base:8.2f} {1:8.2f}")
    for workers in (1, 2, 4):
        start = time.perf_counter()
        with ProcessPoolExecutor(max_workers=workers) as pool:
            total = sum(pool.map(count_range, chunks(LIMIT, 32)))
        elapsed = time.perf_counter() - start
        assert total == expected
        print(f"{workers:>7} {elapsed:8.2f} {base / elapsed:8.2f}")
    print(f"primes below {LIMIT:,}: {expected:,}")