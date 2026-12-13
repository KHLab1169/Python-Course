import statistics

scores = [72, 85, 90, 85, 64, 85, 90, 78]
print("Mean:  ", statistics.mean(scores))
print("Median:", statistics.median(scores))
print("Mode:  ", statistics.mode(scores))
print("Most common score:", max(set(scores), key=scores.count))
