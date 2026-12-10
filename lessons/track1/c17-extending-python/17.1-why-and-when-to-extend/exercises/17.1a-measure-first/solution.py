# Time two ways of adding up the squares of 0 .. 9,999,999.
import time

N = 10_000_000

start = time.perf_counter()
total = 0
for i in range(N):                       # a plain loop, one step at a time
    total += i * i
loop_seconds = time.perf_counter() - start

start = time.perf_counter()
total2 = sum(i * i for i in range(N))    # the built-in sum with a generator expression
sum_seconds = time.perf_counter() - start

assert total == total2                   # both must give the same answer
print(f"Result: {total:,}")
print(f"for loop:            {loop_seconds:.2f} seconds")
print(f"sum() and generator: {sum_seconds:.2f} seconds")

# Sample run (times vary):
# Result: 333,333,283,333,335,000,000
# for loop:            1.56 seconds
# sum() and generator: 1.03 seconds
