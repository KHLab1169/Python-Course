import random


def integers(lo, hi):
    def gen(rng):
        if rng.random() < 0.1:
            return rng.choice([lo, hi])  # edges are where the bugs are
        return rng.randint(lo, hi)

    return gen


def lists(element, max_size):
    def gen(rng):
        return [element(rng) for _ in range(rng.randint(0, max_size))]

    return gen


rng = random.Random(0)
values = [integers(-1000, 1000)(rng) for _ in range(50)]
print("hit the edges:", -1000 in values, 1000 in values)
nested = lists(integers(0, 3), max_size=4)
print([nested(random.Random(5)) for _ in range(2)])
print([nested(rng) for _ in range(3)])
