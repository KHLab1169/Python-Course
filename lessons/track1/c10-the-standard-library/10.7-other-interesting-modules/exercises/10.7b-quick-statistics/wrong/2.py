import statistics

scores = [72, 90, 90, 85, 64, 88, 90, 78]
print("Mean:  ", statistics.mean(scores))
print("Median:", statistics.median(scores))
print("Mode:  ", statistics.mode(scores))
print("Most common score:", max(set(scores), key=scores.count))
