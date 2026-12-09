import random

counts = {}
for _ in range(1000):
    total = random.randint(1, 6) + random.randint(1, 6)
    counts[total] = counts.get(total, 0) + 1

for total in range(2, 13):
    count = counts.get(total, 0)
    bar = "#" * (count // 10)        # one # for every 10 rolls
    print(f"{total:2}: {count:3} {bar}")