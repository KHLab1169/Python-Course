import time
from functools import lru_cache

@lru_cache(maxsize=2)          # decorator syntax is covered in 6.3
def slow_square(n):
    time.sleep(0.1)            # pretend this is expensive
    return n * n

for n in [2, 3, 2, 4, 3]:
    start = time.perf_counter()
    value = slow_square(n)
    took = time.perf_counter() - start
    print(f"{n} -> {value} ({'cached' if took < 0.05 else 'computed'})")
print(slow_square.cache_info())