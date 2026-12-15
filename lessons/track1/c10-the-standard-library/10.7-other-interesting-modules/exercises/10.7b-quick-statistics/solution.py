import statistics
from collections import Counter

scores = [72, 90, 90, 85, 64, 88, 90, 78]

print("Mean:  ", statistics.mean(scores))
print("Median:", statistics.median(scores))
print("Mode:  ", statistics.mode(scores))

value, times = Counter(scores).most_common(1)[0]
print(f"Most common score: {value} ({times} times)")