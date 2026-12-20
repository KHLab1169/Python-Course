# Find a counterexample

Write find_counterexample(prop, gen, runs=200, seed=0), the core of a property-based testing tool.

- prop(value) returns True if the property holds for value.
- gen(rng) returns one generated input, using the random.Random object rng.

Make one random.Random(seed), then draw up to runs inputs with gen, and return the first input for which prop returns False. If none fails, return None. The same seed must always give the same answer.

## Hints

- rng = random.Random(seed), made once, before the loop.
- for _ in range(runs): value = gen(rng); if not prop(value): return value
- After the loop, return None. Don't make a new Random inside the loop, or every draw is the same.

## Explanation

This loop is the whole engine: generate, check, stop at the first failure. The seed is what turns a random test into a reproducible one: give the same seed and the same failing input comes back, so you can debug it. Real tools add two things on top: smarter generators that favour edge cases, and shrinking, which you'll build in A8C.3.
