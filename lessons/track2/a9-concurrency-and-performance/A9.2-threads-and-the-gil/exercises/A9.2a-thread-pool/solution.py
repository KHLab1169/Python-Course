import time
from concurrent.futures import ThreadPoolExecutor

DELAY = 0.1  # the exercise says 0.5 s; scaled down so the demo is quick


def fetch(i):
    time.sleep(DELAY)  # simulated I/O: the thread waits and releases the GIL
    return i * i


def timed(label, fn):
    start = time.perf_counter()
    result = fn()
    elapsed = time.perf_counter() - start
    print(f"{label:<22} {elapsed:6.2f} s")
    return result, elapsed


seq, t_seq = timed("sequential", lambda: [fetch(i) for i in range(20)])

for workers in (5, 20):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        par, t_par = timed(f"pool, {workers} workers", lambda: list(pool.map(fetch, range(20))))
    assert par == seq  # map keeps input order
    print(f"{'':<22} speedup {t_seq / t_par:.1f}x")