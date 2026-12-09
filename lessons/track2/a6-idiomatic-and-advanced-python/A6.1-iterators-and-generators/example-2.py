import itertools
import random

def readings(seed=7):
    rng = random.Random(seed)
    for n in itertools.count(1):              # never ends on its own
        yield n, round(rng.gauss(20, 4), 1)

def above(stream, limit):
    for n, value in stream:
        if value > limit:
            yield n, value

def flagged(stream):
    for n, value in stream:
        yield f"reading #{n}: {value}°C"

alerts = flagged(above(readings(), 26))
for line in itertools.islice(alerts, 3):
    print(line)

def flatten(items):
    for x in items:
        if isinstance(x, list):
            yield from flatten(x)
        else:
            yield x
print(list(flatten([1, [2, [3, 4]], [], 5])))