import time
from concurrent.futures import ProcessPoolExecutor

def count_primes(bounds):
    lo, hi = bounds
    return sum(all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(max(lo, 2), hi))

if __name__ == "__main__":
    ranges = [(i, i + 250_000) for i in range(0, 1_000_000, 250_000)]
    start = time.perf_counter()
    serial = sum(map(count_primes, ranges))
    t1 = time.perf_counter() - start
    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        parallel = sum(pool.map(count_primes, ranges))
    t2 = time.perf_counter() - start
    print(f"{serial} primes in {t1:.1f} s on one core, {parallel} in {t2:.1f} s on four (x{t1 / t2:.1f})")