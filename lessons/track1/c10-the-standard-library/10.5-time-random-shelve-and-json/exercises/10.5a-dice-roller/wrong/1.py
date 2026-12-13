import random

counts = {}
for _ in range(1000):
    total = random.randint(1, 6) * 2
    counts[total] = counts.get(total, 0) + 1
for total in range(2, 13):
    print(f"{total:2}: {counts.get(total, 0):3}")
