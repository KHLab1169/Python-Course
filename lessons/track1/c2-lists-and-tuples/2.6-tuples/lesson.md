# Tuples

Tuples as sequences you cannot change, writing a one-item tuple, the tuple() function, and when a tuple is the better choice.

## Idea

A **tuple** is a sequence you cannot change after it is made. It is written with commas, usually inside brackets: `(3, 4)`. You can index it, slice it, loop over it and use `in` on it, just like a list, but you cannot assign to an item, append or remove.

Why want a sequence that cannot change? Because some data comes as a fixed group whose parts belong together: a point `(x, y)`, a colour `(255, 128, 0)`, a date `(2026, 11, 20)`. Making it a tuple tells the reader "this is one record, not a growing collection", and Python protects it from being changed by mistake. Tuples can also be dictionary keys and set members (when everything inside them is immutable), which lists cannot.

It is the **comma** that makes a tuple, not the brackets. `(5)` is just the number 5 in brackets, while `(5,)` and even `5,` are tuples with one item. Functions often return several values as a tuple, and you can **unpack** it straight into names: `x, y = point`.

## How

- Make one with commas: `t = (1, 2, 3)` or just `t = 1, 2, 3`. Empty tuple: `()`. One item: `(x,)`.
- Index, slice, `len`, `in`, `+` and `*` all work and return new tuples.
- Assigning to an item raises a TypeError.
- `tuple(seq)` builds a tuple from any sequence.
- Unpack into names: `x, y = (3, 4)`. The number of names must match.
- Methods: only `count` and `index`, since nothing can change.

## Common mistakes

**Leaving out the comma in a one-item tuple.** `("solo")` is just a string. Write `("solo",)`.

**Trying to change a tuple.** Build a new one instead: `point = (10, point[1])`.

**Unpacking the wrong number of values.** `x, y = (1, 2, 3)` raises a ValueError. Use `x, y, *rest = ...` to collect extras.

**Thinking a tuple's contents can never change.** A tuple holding a list can't swap that list for another, but the list itself can still change.

## Key points

- A tuple is a sequence that cannot be changed; the comma makes it.
- Use tuples for fixed records (points, dates, colours) and lists for collections that grow.
- Unpack a tuple into names: `x, y = point`.
- Tuples can be dictionary keys, as long as everything inside them is immutable too; lists cannot.
