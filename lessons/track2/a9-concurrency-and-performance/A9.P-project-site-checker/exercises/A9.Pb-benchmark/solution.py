# --- bench.py ---
# Uses sitecheck.py from the previous step, in the same folder.
import random
import statistics
import time

from sitecheck import check_async, check_sequential, check_threads, start_test_server

random.seed(42)
base = start_test_server()
# 100 URLs: mostly 20-80 ms responses, plus a few failures, like a real link list.
urls = [f"{base}/ok/{random.randint(20, 80)}" for _ in range(95)]
urls += [f"{base}/status/404", f"{base}/status/500", f"{base}/status/503", f"{base}/hang",
         "http://127.0.0.1:1/"]
random.shuffle(urls)

rows = []
reference = None
for checker in (check_sequential, check_threads, check_async):
    start = time.perf_counter()
    results = checker(urls)
    total = time.perf_counter() - start
    outcomes = [outcome for _, outcome, _ in results]
    reference = reference or outcomes
    assert outcomes == reference, "every version must report the same outcomes"
    median_ms = statistics.median(seconds for _, _, seconds in results) * 1000
    rows.append((checker.__name__, total, median_ms))

base_total = rows[0][1]
print(f"{'version':<17} {'total s':>8} {'speedup':>8} {'median ms/URL':>14}")
for name, total, median_ms in rows:
    print(f"{name:<17} {total:8.2f} {base_total / total:7.1f}x {median_ms:14.0f}")
print("failures:", sorted(o for o in reference if o != "200"))