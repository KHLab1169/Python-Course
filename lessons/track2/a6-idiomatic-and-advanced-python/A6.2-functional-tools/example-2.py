from functools import cache, partial, reduce
import math
import time

print(reduce(lambda acc, word: acc + len(word), ["tea", "for", "two"], 0))
print(reduce(math.gcd, [84, 126, 210]), math.prod([2, 3, 7]))

price = partial(round, ndigits=2)
to_binary = partial(int, base=2)
print(price(3.14159), to_binary("101101"))

@cache
def slow_lookup(code):
    time.sleep(0.2)
    return code.upper()

start = time.perf_counter()
results = [slow_lookup(c) for c in ["yul", "yyz", "yul", "yul", "yyz"]]
print(results, "five calls in under 0.5 s:", time.perf_counter() - start < 0.5)
print(slow_lookup.cache_info())