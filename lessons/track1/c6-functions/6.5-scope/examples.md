# Examples for 6.5

## Worked example: Where names live

Names assigned inside a function are local to it. An inner function can use names from the function around it, even after that function has finished; this is called a closure.

## Example 1: Local, global and the UnboundLocalError

Reading `rate` works. Assigning `counter` inside `broken_increment` makes it local, so the read on the right side would fail with an UnboundLocalError (uncomment a call to see it). Passing the value in and returning the new one avoids `global` entirely.

## Example 2: Closures remember their surroundings

Each call to `make_multiplier` creates a new `multiply` that remembers its own `factor`. Each counter keeps its own `count`, which `nonlocal` lets `step` update, so `a` reaches 3 while `b` is still at 1.
