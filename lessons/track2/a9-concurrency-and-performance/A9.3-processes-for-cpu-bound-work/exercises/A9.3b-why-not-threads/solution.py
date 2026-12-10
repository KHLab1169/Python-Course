import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

LIMIT = 400_000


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
    return sum(1 for n in range(lo, hi) if is_prime(n))


CHUNKS = [(i, i + LIMIT // 16) for i in range(0, LIMIT, LIMIT // 16)]


def run(executor_cls):
    start = time.perf_counter()
    with executor_cls(max_workers=2) as pool:
        total = sum(pool.map(count_range, CHUNKS))
    return total, time.perf_counter() - start


if __name__ == "__main__":
    start = time.perf_counter()
    expected = sum(map(count_range, CHUNKS))
    print(f"{'sequential':<20}{time.perf_counter() - start:.2f} s")
    for cls in (ThreadPoolExecutor, ProcessPoolExecutor):
        total, elapsed = run(cls)
        assert total == expected
        print(f"{cls.__name__:<20}{elapsed:.2f} s")