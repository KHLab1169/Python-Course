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
