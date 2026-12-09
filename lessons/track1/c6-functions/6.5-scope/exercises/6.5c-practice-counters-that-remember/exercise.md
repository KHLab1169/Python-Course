# Practice: Counters that remember

Write make_counter(start=0, step=1) that returns a function. Each call of the returned function returns the next value: start + step, then start + 2 * step, and so on.

Specification:
- Use a closure with nonlocal, not a global variable.
- Each counter made by make_counter keeps its own count.

Examples:
- c = make_counter(); c(), c(), c() return 1, 2, 3
- d = make_counter(10, 5); d(), d() return 15, 20

Edge cases: two counters do not affect each other; a negative step counts down.

## Hints

- Store the current value in a variable inside make_counter.
- The inner function needs nonlocal value to change it.
- Return the inner function itself, without calling it.

## Explanation

A closure remembers the variables of the function that created it, so each call to make_counter creates a fresh, private count. A global would be shared by every counter, which the independence test catches.
