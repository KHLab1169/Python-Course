# Applying the rubric to three earlier scripts, with stand-ins small enough to run here.
#   1. log analyzer (3.P): parse many lines        -> CPU-bound     -> try processes
#   2. API client (10.1): many HTTP calls          -> I/O-bound     -> threads
#   3. prime counting (9.3): pure-Python maths     -> CPU-bound     -> processes
import re
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

LINE = re.compile(r"(\S+) (\S+) (\w+) (\w+): (.*)")


def parse_logs(chunk):
    lines = [f"2026-10-31 12:00:{i % 60:02d} ERROR db: timeout {i}" for i in chunk]
    return sum(1 for line in lines if LINE.match(line).group(3) == "ERROR")


def api_call(i):
    time.sleep(0.05)  # stands in for a 50 ms HTTP request
    return i


def count_primes(bounds):
    lo, hi = bounds
    return sum(1 for n in range(max(lo, 2), hi) if all(n % f for f in range(2, int(n**0.5) + 1)))


def bench(label, fn, items):
    timings = {}
    start = time.perf_counter()
    expected = list(map(fn, items))
    timings["sequential"] = time.perf_counter() - start
    for name, cls in (("threads", ThreadPoolExecutor), ("processes", ProcessPoolExecutor)):
        start = time.perf_counter()
        with cls(max_workers=4) as pool:
            assert list(pool.map(fn, items)) == expected
        timings[name] = time.perf_counter() - start
    best = min(timings, key=timings.get)
    row = "  ".join(f"{k} {v:5.2f}s" for k, v in timings.items())
    print(f"{label:<14} {row}   best: {best}")


if __name__ == "__main__":
    bench("log analyzer", parse_logs, [range(i, i + 50_000) for i in range(0, 400_000, 50_000)])
    bench("API client", api_call, range(40))
    bench("prime count", count_primes, [(i, i + 25_000) for i in range(0, 200_000, 25_000)])

# Findings (one run on a 2-core machine; yours will differ):
#   log analyzer   sequential 0.50s  threads 0.49s  processes 0.28s
#   API client     sequential 2.01s  threads 0.50s  processes 0.53s
#   prime count    sequential 0.55s  threads 0.58s  processes 0.28s
# - API client: threads cut 2.0 s to 0.5 s, as predicted (40 calls / 4 workers x 50 ms).
#   Processes match it here but cost more memory and start-up time; threads are the
#   simpler fit for waiting.
# - Prime counting and log parsing: processes roughly halve the time on 2 cores; threads
#   are no faster than sequential because the GIL lets one thread compute at a time.
# - The rubric held for all three. The surprise: the log parser counted as CPU-bound only
#   because the stand-in builds lines in memory. A real log analyzer reading one file from
#   disk spends much of its time on I/O, so measure the real script before adding workers.