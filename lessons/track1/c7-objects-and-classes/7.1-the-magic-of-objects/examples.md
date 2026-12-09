# Examples for 7.1

## Worked example: One function, many kinds of objects

describe never asks what kind of object it was given. It only needs len() to work, so strings, lists and tuples are all welcome. That idea is called polymorphism: the same code works with many forms of object.

## Example 1: One operation, many types

`len` asks each object for its length and each answers in its own way. `+` means addition for numbers and joining for sequences. `first_and_last` never checks types: it works on anything that supports indexing, which is duck typing in action.

## Example 2: One operation, many kinds of object

`len`, `count` and `+` work on strings, lists, tuples and dictionaries, and each type does the sensible thing for itself. Code that just calls `len(x)` works for all of them without asking what `x` is: that is polymorphism, and the next lesson lets your own classes join in.
