import time

numbers = list(range(100_000))
as_set = set(numbers)
targets = range(99_000, 100_000)            # 1000 lookups near the end

start = time.perf_counter()
found = sum(1 for t in targets if t in numbers)   # walks through the list every time
list_time = time.perf_counter() - start

start = time.perf_counter()
found = sum(1 for t in targets if t in as_set)    # a set jumps straight to the answer
set_time = time.perf_counter() - start

print(f"list: {list_time:.4f} seconds")
print(f"set:  {set_time:.6f} seconds")
print(f"The set was roughly {list_time / set_time:,.0f} times faster")
