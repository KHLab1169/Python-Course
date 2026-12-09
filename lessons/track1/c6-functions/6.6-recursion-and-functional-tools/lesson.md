# Recursion and functional tools

Functions that call themselves, base cases, factorial, power and binary search, plus map, filter and lambda.

## Idea

A **recursive** function is one that calls itself. It solves a problem by reducing it to a smaller version of the same problem, until it reaches a case so small the answer is obvious: the **base case**. Factorial is the classic example: `5!` is `5 * 4!`, and `1!` (or `0!`) is simply 1. Every recursive function needs a base case and a step that moves towards it, or it calls itself until Python stops it with a RecursionError.

Recursion fits problems that are naturally nested: folders inside folders, menus inside menus, splitting a search in half again and again. **Binary search** finds an item in a sorted list by looking at the middle and throwing away the half that cannot contain it, so even a million items take only about twenty steps. For simple counting loops, an ordinary loop is clearer and faster.

Python also lets you treat functions as values. **map** applies a function to every item, **filter** keeps the items for which a function returns true, and **lambda** writes a tiny unnamed function in place: `lambda x: x * 2`. They are worth recognising, but list comprehensions usually say the same thing more readably.

## How

- A recursive function needs a **base case** that returns without recursing, and a **recursive case** that calls itself on a smaller input.
- Each call has its own local names, waiting on the call stack until the inner calls return.
- Python stops runaway recursion with a RecursionError (around 1000 levels deep by default).
- `map(func, items)` and `filter(func, items)` return lazy iterators; wrap them in `list()` to see the values.
- `lambda params: expression` is a one-line function, handy as a `key=` for `sorted`.
- Comprehensions are usually clearer than `map` and `filter`.

## Common mistakes

**No base case, or a step that does not shrink the problem.** The function recurses forever and ends in a RecursionError.

**Forgetting to return the recursive result.** `factorial(n - 1)` without `return n * ...` throws the answer away and the function returns `None`.

**Recursing where a loop is simpler.** Summing a flat list is clearer with `sum()` or a loop. Save recursion for nested problems.

**Expecting `map` to give a list.** It gives an iterator that is used up after one pass. Wrap it in `list()` if you need to keep the values.

## Key points

- Recursion = a base case plus a call on a smaller problem.
- It suits nested structures and divide-in-half searches; loops suit simple repetition.
- Binary search on sorted data needs only about log2(n) steps.
- `map`, `filter` and `lambda` exist, but comprehensions are usually clearer.
