# Generators

Writing generators with yield, generator expressions, recursive generators for nested lists, and a short look at send.

## Idea

Writing an iterator class takes boilerplate: `__iter__`, `__next__`, saved state, StopIteration. A **generator** does the same job with an ordinary-looking function. Any function that contains `yield` becomes a generator function: calling it does not run the body, but returns a generator object. Each `next()` runs the body until the next `yield`, hands that value out, and **pauses** right there with all local variables intact. When the function ends, StopIteration is raised for you.

Because a generator pauses, `while True:` inside it is perfectly safe: it only runs when someone asks for the next value. Generators are perfect for pipelines: one reads lines, the next filters them, the next transforms them, and only one line is in memory at a time.

**Generator expressions** are the comprehension form: `(x * x for x in nums)` with round brackets instead of square ones. They produce values lazily, so `sum(x * x for x in range(10_000_000))` needs no big list. A generator can also call itself recursively with `yield from`, which neatly flattens nested structures.

## How

- A function with `yield` is a generator function; calling it returns a generator, without running the body yet.
- Each `next()` runs to the next `yield` and pauses; local variables are kept.
- Returning (or falling off the end) raises StopIteration automatically.
- `(expr for x in items)` is a generator expression; inside a function call the extra brackets can be dropped: `sum(x for x in nums)`.
- `yield from other` yields every value of another iterable, which suits recursion.
- Generators are used up after one pass, like any iterator.

## Common mistakes

**Expecting a generator function to run when called.** Calling it only creates the generator; nothing happens until you loop over it or call `next`.

**Using `return value` to send out results.** In a generator, `return` just ends it. Use `yield` for each value.

**Reusing a used-up generator.** Call the generator function again to get a fresh one.

**Writing a list comprehension where a generator expression would do.** `sum([x for x in huge])` builds the whole list first; `sum(x for x in huge)` does not.

## Key points

- `yield` turns a function into a generator that pauses between values.
- Generators are lazy, so endless loops inside them are safe.
- `(x for x in items)` is a lazy generator expression.
- `yield from` hands on another iterable's values and suits recursion.
