# hotspot.py: three jobs. Profile first, then fix only the slow one.
import cProfile
import pstats
import random

def load_words(n):
    random.seed(1)                                        # same words every run
    return ["".join(random.choice("abcdefgh") for _ in range(4)) for _ in range(n)]

def unique_slow(words):
    seen = []
    for w in words:
        if w not in seen:            # searching a list: gets slower as the list grows
            seen.append(w)
    return seen

def unique_fast(words):
    return list(dict.fromkeys(words))   # a dictionary remembers what it has seen, instantly

def report(words):
    return ", ".join(sorted(words)[:5])

def main(unique):
    words = load_words(20_000)
    distinct = unique(words)
    print(len(distinct), "distinct words; first five:", report(distinct))

for version in (unique_slow, unique_fast):
    print("Using", version.__name__)
    cProfile.run(f"main({version.__name__})", "hotspot.prof")
    pstats.Stats("hotspot.prof").sort_stats("cumulative").print_stats(4)

# Sample run (times vary):
# Using unique_slow
# 4078 distinct words; first five: aaaa, aaab, aaac, aaad, aaae
#          683942 function calls in 0.788 seconds
#    ncalls  tottime  percall  cumtime  percall filename:lineno(function)
#         1    0.000    0.000    0.787    0.787 hotspot.py:24(main)
#         1    0.552    0.552    0.553    0.553 hotspot.py:11(unique_slow)
# Using unique_fast
# 4078 distinct words; first five: aaaa, aaab, aaac, aaad, aaae
#          679865 function calls in 0.226 seconds
#    ncalls  tottime  percall  cumtime  percall filename:lineno(function)
#         1    0.000    0.000    0.225    0.225 hotspot.py:24(main)
#         1    0.011    0.011    0.221    0.221 hotspot.py:7(load_words)
#
# With unique_slow, that one function takes most of the time. Switching it to
# unique_fast (a dictionary instead of a list search) removes the hot spot entirely,
# with no C code needed.
