# Fibonacci generator

Write an infinite generator and take the first 20 values with itertools.islice.

## Hints

- An infinite generator is a while True loop that yields.
- Keep two variables, a and b, and update them together on each step.
- a, b = b, a + b swaps in one step. itertools.islice(gen, 20) takes the first 20 without a list of everything.

## Explanation

The generator keeps its local state between yields, so it can run forever without storing earlier values. islice stops pulling after 20 items. Calling list(fibonacci()) without islice would never finish, which is the classic mistake with infinite generators.
