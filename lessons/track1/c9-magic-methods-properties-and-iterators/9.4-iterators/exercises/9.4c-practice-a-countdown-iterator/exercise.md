# Practice: A countdown iterator

Write a class Countdown that is its own iterator.

Specification:
- Countdown(n) produces n, n - 1, ..., 1 when iterated.
- __iter__ returns self; __next__ returns the next number or raises StopIteration when done.
- Once used up, it stays used up.

Examples:
- list(Countdown(3)) returns [3, 2, 1]
- c = Countdown(2); next(c) is 2; next(c) is 1; next(c) raises StopIteration

Edge cases: Countdown(0) produces nothing.

## Hints

- Keep the next number to return in an attribute.
- __next__ raises StopIteration when the number reaches 0.
- __iter__ just returns self.

## Explanation

An iterator remembers where it is, which is why it can only be used once: the for loop calls __next__ until StopIteration. Getting the stop condition right (<= 0) is the usual off-by-one trap.
