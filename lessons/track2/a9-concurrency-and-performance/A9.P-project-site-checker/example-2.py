import statistics
import time

def benchmark(fn, repeat=5):
    times = []
    for _ in range(repeat):
        start = time.perf_counter()
        fn()
        times.append(time.perf_counter() - start)
    return min(times), statistics.median(times)

def simulated(n_urls, concurrency, delay=0.02):
    rounds = -(-n_urls // concurrency)           # ceiling division: batches of requests
    time.sleep(rounds * delay)

print(f"{'urls':>5} {'limit':>5} {'rounds':>6}  faster than limit 1?")
base = {}
for n in (10, 40):
    for limit in (1, 5, 20):
        best, median = benchmark(lambda: simulated(n, limit))
        base.setdefault(n, best)
        print(f"{n:>5} {limit:>5} {-(-n // limit):>6}  {'baseline' if limit == 1 else best < base[n] / 2}")