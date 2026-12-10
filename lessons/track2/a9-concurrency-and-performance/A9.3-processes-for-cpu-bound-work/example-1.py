import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

Path("primes.py").write_text('''
def count_primes(limit):
    count = 0
    for n in range(2, limit):
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            count += 1
    return count
''')
sys.path.insert(0, os.getcwd())
from primes import count_primes

def main():
    chunks = [60_000] * 4
    start = time.perf_counter()
    serial = [count_primes(c) for c in chunks]
    t_serial = time.perf_counter() - start

    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        parallel = list(pool.map(count_primes, chunks))
    t_parallel = time.perf_counter() - start

    print("same answers:", serial == parallel, serial[0])
    cores = os.cpu_count() or 1
    if cores >= 2:
        print("processes faster than serial on this", "multi-core machine:", t_parallel < t_serial)
    else:
        print("only one core here, so no speed-up is possible")

if __name__ == "__main__":
    main()