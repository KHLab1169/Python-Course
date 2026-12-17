# Generic stack

Write a typed Stack[T] and a TypeVar function that preserves input types.

The class is `Stack`, with the methods `push(item)`, `pop()` and `peek()`.

## Hints

- Declare the class as class Stack[T]: and store items in a list[T].
- push takes a T, pop and peek return a T. Raise IndexError when empty instead of returning None.
- For the function, a type parameter with a bound, like [S: Sized], keeps the caller's exact type in the result.

## Explanation

Stack[T] is parametrised by its element type, so a Stack[int] rejects strings at check time. longest returns S, not Sized, so the caller gets back a str or list[int] and can keep using its methods. In code that must run on Python 3.11 or earlier, write T = TypeVar('T') and Generic[T] instead.

## Checklist

- Write a typed Stack[T] and a TypeVar function that preserves input types
- pop and peek on an empty Stack raise IndexError instead of returning None
- mypy accepts a Stack[int] with ints and rejects a str, and the function returns the caller's own type
- The code is split into functions with clear names, and has no leftover debug prints
