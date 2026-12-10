# Counter closure

Write make_counter() that returns a function which returns 1, 2, 3 and so on at each call, using nonlocal.

## Hints

- Inside make_counter, set count = 0 and define an inner function counter().
- counter needs to change count, which belongs to the outer function. Declare it with nonlocal count.
- counter adds 1 to count and returns it; make_counter returns counter itself (no parentheses).

## Explanation

Each call to make_counter creates a new count, which only its own counter can see. Without nonlocal, count += 1 would try to create a new local count and fail with UnboundLocalError.
