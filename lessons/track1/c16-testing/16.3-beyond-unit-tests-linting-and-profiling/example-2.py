import cProfile
import io
import pstats
import timeit

def slow_unique(items):
    seen = []
    for x in items:
        if x not in seen:          # searching a list gets slower as it grows
            seen.append(x)
    return seen

def load():
    return [i % 3000 for i in range(30000)]

def report(data):
    return len(data)

def main():
    data = load()
    unique = slow_unique(data)
    return report(unique)

profiler = cProfile.Profile()
profiler.runcall(main)
stats = pstats.Stats(profiler, stream=io.StringIO()).sort_stats("cumulative")
slowest = max(((func[2], s[3]) for func, s in stats.stats.items() if func[2] in ("load", "slow_unique", "report")), key=lambda x: x[1])
print("function using the most time:", slowest[0])

as_list = timeit.timeit("2999 in data", setup="data = list(range(3000))", number=2000)
as_set = timeit.timeit("2999 in data", setup="data = set(range(3000))", number=2000)
print("set lookup faster than list lookup:", as_set < as_list)