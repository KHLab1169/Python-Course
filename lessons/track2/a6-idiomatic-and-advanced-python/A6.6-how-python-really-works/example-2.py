import gc
import sys
import threading
import time

data = []
print("references:", sys.getrefcount(data) - 1)
alias = data
holder = {"d": data}
print("after two more:", sys.getrefcount(data) - 1)
del alias, holder
print("after deleting them:", sys.getrefcount(data) - 1)

class Node:
    pass
a, b = Node(), Node()
a.other, b.other = b, a          # a reference cycle
del a, b
print("cycle objects collected:", gc.collect() >= 2)

def count(n):
    while n:
        n -= 1

start = time.perf_counter()
count(3_000_000)
count(3_000_000)
serial = time.perf_counter() - start
threads = [threading.Thread(target=count, args=(3_000_000,)) for _ in range(2)]
start = time.perf_counter()
for t in threads: t.start()
for t in threads: t.join()
threaded = time.perf_counter() - start
print("two threads at least 1.5x faster for pure Python work:", serial / threaded > 1.5)