# Examples for A6.2

## Worked example: map, filter, reduce and partial

Comprehensions usually read better than map and filter with a lambda. partial and key functions are where functional style pays off most in everyday Python.

## Example 1: Functions as values: a dispatch table and higher-order functions

Functions sit in a dictionary like any other value, so a lookup chooses the operation. `make_multiplier` returns a new function, and `apply_twice` takes one. `filter(None, ...)` keeps only truthy items, a handy idiom.

## Example 2: reduce, partial and caching

`reduce` folds a list into one value: a running total, or the greatest common divisor of several numbers. `partial` created specialised versions of `round` and `int`. The cache made only two real (slow) lookups for five calls, as `cache_info` confirms.
