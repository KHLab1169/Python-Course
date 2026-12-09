import statistics
import time


def benchmark(fn, *args, repeat=5):
    """Run fn several times and summarise. Report the minimum and the median, not one run."""
    times = []
    for _ in range(repeat):
        start = time.perf_counter()
        fn(*args)
        times.append(time.perf_counter() - start)
    return {"best": min(times), "median": statistics.median(times), "runs": repeat}


def work(n):
    return sorted(range(n, 0, -1))


for n in (10_000, 100_000):
    r = benchmark(work, n)
    print(f"n={n:>7,}  best {r['best'] * 1000:6.2f} ms  median {r['median'] * 1000:6.2f} ms")