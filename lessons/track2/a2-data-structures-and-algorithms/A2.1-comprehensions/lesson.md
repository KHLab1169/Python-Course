# Comprehensions

List, dict and set comprehensions, generator expressions, and when a loop reads better.

## Idea

A **comprehension** builds a collection from an iterable in one expression: `[f(x) for x in items if cond(x)]` for a list, `{k: v for ...}` for a dict, `{x for ...}` for a set. It replaces the "create an empty list, loop, append" pattern with a line that says what the result is, and it runs a little faster.

A **generator expression** looks the same with parentheses, `(f(x) for x in items)`, but builds nothing: it produces values one at a time as they are requested. Passed straight into a function such as `sum`, `max`, `any` or `"".join`, it processes a million items with almost no memory: `sum(len(line) for line in file)`.

Comprehensions can nest (`for row in grid for x in row` flattens a grid, reading left to right like nested loops) and filter at any level. But readability is the goal. When a comprehension needs several conditions, side effects (printing, appending elsewhere) or more than two `for` clauses, a plain loop reads better. Comprehensions are for building values, not for running actions.

## How

- `[expr for x in it if cond]`, `{k: v for k, v in pairs}`, `{expr for x in it}`.
- Conditional value (not filter): `[x if x > 0 else 0 for x in nums]`, with the `if` before `for`.
- Generator expression: `(expr for x in it)`; inside a call, drop the extra parentheses: `sum(x * x for x in nums)`.
- Nested: `[x for row in grid for x in row]` reads like the loops in order.
- `any(...)` and `all(...)` stop early on generator expressions.
- If it does not fit on one or two lines, use a loop.

## Common mistakes

**Comprehensions for side effects**, like `[print(x) for x in items]`. Use a loop.

**Putting the `if/else` in the wrong place.** Filtering `if` goes at the end; a value choice goes at the front.

**Reusing a generator.** It is used up after one pass; a second `sum` gives 0.

## Key points

- List, dict and set comprehensions build collections clearly.
- A trailing `if` filters; a leading `x if c else y` transforms.
- Generator expressions are lazy: little memory, early stopping with `any`/`all`.
- Prefer a loop when the comprehension gets complicated.
