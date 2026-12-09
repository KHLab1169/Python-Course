import time

def has_duplicates_slow(items):          # compares every pair: about n*n/2 checks
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False

def has_duplicates_fast(items):          # a set remembers what it has seen
    return len(set(items)) != len(items)

data = list(range(3000)) + [2999]

start = time.perf_counter()
slow = has_duplicates_slow(data)
slow_time = time.perf_counter() - start

start = time.perf_counter()
fast = has_duplicates_fast(data)
fast_time = time.perf_counter() - start

print("same answer:", slow == fast)
print("set version at least 100 times faster:", slow_time > 100 * fast_time)