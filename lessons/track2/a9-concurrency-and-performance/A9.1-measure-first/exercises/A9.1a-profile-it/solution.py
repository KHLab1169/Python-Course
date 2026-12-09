import cProfile
import pstats
import random
import time
from collections import Counter


def repeated_words_slow(words):
    """Words that appear more than once, in first-seen order."""
    result = []
    for word in words:
        if words.count(word) > 1 and word not in result:  # count() rescans the list
            result.append(word)
    return result


def repeated_words_fast(words):
    counts = Counter(words)  # one pass
    return [word for word in counts if counts[word] > 1]  # Counter keeps first-seen order


random.seed(1)
vocab = [f"w{i}" for i in range(4000)]
words = [random.choice(vocab) for _ in range(6000)]

# 1. Profile: which function is the time actually spent in?
profiler = cProfile.Profile()
profiler.enable()
repeated_words_slow(words)
profiler.disable()
pstats.Stats(profiler).sort_stats("tottime").print_stats(3)

# 2. Fix and confirm the answer is unchanged.
assert repeated_words_slow(words) == repeated_words_fast(words)

# 3. Measure the speedup.
for fn in (repeated_words_slow, repeated_words_fast):
    start = time.perf_counter()
    fn(words)
    print(f"{fn.__name__:<20} {time.perf_counter() - start:.4f} s")