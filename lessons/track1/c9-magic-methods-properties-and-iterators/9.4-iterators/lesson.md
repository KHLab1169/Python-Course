# Iterators

The iterator protocol with __iter__ and __next__, why iterators are useful, and turning an iterator into a list.

## Idea

Every `for` loop in Python uses the **iterator protocol**. First it calls `iter(thing)` to get an **iterator**, an object that remembers a position. Then it calls `next(iterator)` again and again; each call returns the next value. When there are no more values, the iterator raises **StopIteration**, and the loop ends quietly. Lists, strings, dictionaries, files and ranges all follow this protocol.

You can make your own iterators by writing a class with two methods: `__iter__`, which returns the iterator (an iterator simply returns `self`), and `__next__`, which returns the next value or raises StopIteration. The object keeps whatever state it needs between calls.

Iterators are **lazy**: they produce one value at a time, only when asked. That means they can represent sequences that are huge or even endless (all the Fibonacci numbers, every line of a 10 GB log file) using almost no memory. The price is that an iterator is **used up** after one pass: once it has raised StopIteration, it stays empty. To keep the values, turn it into a list with `list(...)`, but only when you know it is finite.

## How

- `iter(obj)` gets an iterator; `next(it)` gets the next value; StopIteration means "no more".
- A `for` loop calls `iter` once and `next` until StopIteration.
- Your own iterator: `__iter__` returns `self`; `__next__` returns a value or raises StopIteration.
- Iterators are used up after one pass; an iterable like a list can give out fresh iterators again and again.
- `next(it, default)` returns `default` instead of raising at the end.
- `list(it)`, `sum(it)`, `max(it)` consume an iterator; never call them on an endless one.

## Common mistakes

**Looping over the same iterator twice.** The second loop gets nothing. Use a list if you need several passes, or make a new iterator.

**Calling `list()` on an endless iterator.** It never finishes. Use `islice` or a loop with `break`.

**Forgetting to raise StopIteration in a finite iterator.** A `for` loop over it never ends.

**Making a class its own iterator when it should be reusable.** A collection's `__iter__` should return a new iterator each time (a generator, next lesson, makes that easy).

## Key points

- `for` loops use `iter()` and `next()`; StopIteration ends them.
- Write an iterator with `__iter__` (return `self`) and `__next__`.
- Iterators are lazy, so they can be huge or endless.
- An iterator is used up after one pass; `list()` keeps the values.
