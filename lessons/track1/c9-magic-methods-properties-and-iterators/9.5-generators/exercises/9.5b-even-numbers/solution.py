import itertools


def evens():
    n = 0
    while True:          # endless, but safe: it only runs when asked
        yield n
        n += 2


gen = evens()
first_ten = [next(gen) for _ in range(10)]
print(first_ten)                              # [0, 2, 4, ..., 18]

print(list(itertools.islice(evens(), 5)))     # [0, 2, 4, 6, 8]