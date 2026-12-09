# Iterators and generators

The iterator protocol, yield, generator pipelines and lazy evaluation.

## Idea

Every `for` loop runs on the **iterator protocol**. `iter(obj)` asks an **iterable** for an **iterator**; `next(iterator)` returns the next value, and raises `StopIteration` when there are none left, which is how `for` knows to stop. Lists, dicts, files and ranges are iterables; an iterator is a one-way cursor over them that remembers its position and is used up after one pass.

Writing `__iter__` and `__next__` by hand works, but a **generator function** is far easier: any function containing `yield` returns a generator, an iterator whose code runs only when the next value is requested and pauses at each `yield`, keeping its local variables until it resumes. This is **lazy evaluation**: values are produced one at a time, on demand, so a generator can describe an enormous or even infinite sequence while holding a single value in memory.

Generators **compose** into pipelines, like Unix pipes: read lines → parse → filter → transform, each stage a small generator consuming the previous one. Nothing runs until the final consumer (a `for` loop, `sum`, `list`) pulls values through, and memory stays flat however large the input. `yield from other` delegates to another iterable, handy for flattening and recursion.

## How

- `it = iter(x)`; `next(it)`; `next(it, default)` avoids StopIteration.
- A function with `yield` returns a generator; it runs up to the next `yield` on each `next()`.
- Generators are single-use: loop again by calling the function again.
- Pipelines: `parsed = (parse(l) for l in lines)`, then `errors = (r for r in parsed if r.level == "ERROR")`.
- `yield from iterable` yields every item of another iterable.
- Infinite generators are fine; stop them with `itertools.islice` or `break`.

## Common mistakes

**Iterating a generator twice.** The second pass is empty. Recreate it, or store a list if you really need it twice.

**Calling `list()` on a huge or infinite generator.** You lose the laziness, or never finish. Consume it gradually.

**Expecting generator code to run when it is created.** Nothing happens until the first `next`.

## Key points

- `iter` and `next` drive every loop; StopIteration ends it.
- `yield` turns a function into a lazy, resumable generator.
- Generators are single-use and hold one value at a time.
- Chain generators into pipelines; `yield from` delegates.
