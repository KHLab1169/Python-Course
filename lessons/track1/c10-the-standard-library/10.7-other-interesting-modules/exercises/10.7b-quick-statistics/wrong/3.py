import statistics
from collections import Counter

scores = [72, 85, 90, 85, 64, 85, 90, 78]
print("Mean:  ", statistics.mean(scores))
print("Median:", scores[len(scores) // 2])
print("Mode:  ", max(scores))
print("Most common:", Counter(scores).most_common(1))
