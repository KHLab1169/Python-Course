from collections import Counter

log_lines = [
    "09:00 INFO start",
    "09:00 ERROR db timeout",
    "09:01 ERROR db timeout",
    "nonsense",
    "09:01 INFO ok",
]
levels, minutes, bad = Counter(), Counter(), 0
for line in log_lines:              # in real life: for line in open(path)
    parts = line.split(maxsplit=2)
    if len(parts) < 3:
        bad += 1
        continue
    minute, level, _message = parts
    levels[level] += 1
    minutes[minute] += 1
print(levels.most_common())
print(minutes.most_common(1), "malformed:", bad)