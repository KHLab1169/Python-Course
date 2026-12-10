# Functional tools

Lambdas, map, filter, reduce, functools.partial and caching.

## Idea

In Python, functions are **objects**: they can be stored in variables, passed as arguments and returned from other functions. That makes a functional style possible. A **lambda** is a small anonymous function written as an expression, `lambda x: x * 2`, best for short keys and callbacks; anything longer deserves a `def` with a name.

`map(f, items)` applies a function to every item and `filter(pred, items)` keeps items for which the predicate is true; both are lazy iterators. In everyday Python, comprehensions usually read better (`[f(x) for x in items if p(x)]`), but `map` is neat with an existing function: `map(str.strip, lines)`. `functools.reduce(f, items, start)` folds a sequence into one value by applying `f` repeatedly; for sums, products and maxima the built-ins (`sum`, `math.prod`, `max`) are clearer.

`functools.partial(f, arg)` **pre-fills** arguments, creating a specialised function: `partial(round, ndigits=2)`. `functools.lru_cache` and `functools.cache` **memoise** pure functions, remembering results for arguments already seen. The `operator` module provides functions for operators (`operator.add`, `itemgetter`, `attrgetter`, `methodcaller`) that make these tools read well.

## How

- `lambda args: expression`; prefer `def` for anything non-trivial.
- `map(f, it)`, `filter(pred, it)`: lazy; wrap in `list()` to see results.
- `reduce(f, it, initial)` folds; prefer `sum`, `math.prod`, `max`, `"".join` when they fit.
- `partial(f, *args, **kwargs)` pre-fills arguments.
- `@cache` / `@lru_cache(maxsize=N)` for pure, expensive functions.
- `operator.mul`, `itemgetter`, `attrgetter`, `methodcaller("upper")`.

## Common mistakes

**Long lambdas.** They are hard to read and debug. Use a named `def`.

**`list(map(lambda x: ..., items))` where a comprehension is clearer.** Prefer the comprehension.

**Caching functions with side effects or changing data.** The cache returns stale results. Only cache pure functions.

## Key points

- Functions are objects: store, pass and return them.
- `map` and `filter` are lazy; comprehensions are often clearer.
- `reduce` folds; built-ins usually say it better.
- `partial` pre-fills arguments; `cache` memoises pure functions.
