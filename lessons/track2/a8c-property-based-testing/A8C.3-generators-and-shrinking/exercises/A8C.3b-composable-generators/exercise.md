# Composable generators

Write three functions that each return a generator: a function that takes a random.Random object rng and returns one value.

- integers(lo, hi): integers from lo to hi, both included. Bias towards the edges: about one draw in ten should be exactly lo or hi.
- lists(element, max_size): lists of 0 to max_size items (both possible), each item drawn from the generator element.
- one_of(*gens): each value comes from one of the given generators, chosen at random.

Draw every random choice from the rng you are given, never from the random module directly, so the same seed always gives the same values.

## Hints

- Each function defines an inner def gen(rng): ... and returns gen. The inner function remembers lo, hi, element or gens.
- integers: if rng.random() < 0.1: return rng.choice([lo, hi]); otherwise return rng.randint(lo, hi).
- lists: [element(rng) for _ in range(rng.randint(0, max_size))]. one_of: rng.choice(gens)(rng).

## Explanation

Because a generator is just a function of rng, generators nest freely: lists(one_of(integers(0, 9), lists(integers(-1, 1), 3)), 5) describes a list of mixed numbers and small lists, with no extra code. The edge bias makes boundaries appear in a few dozen draws instead of almost never, and threading the same rng through every level is what makes a whole nested value reproducible from one seed.
