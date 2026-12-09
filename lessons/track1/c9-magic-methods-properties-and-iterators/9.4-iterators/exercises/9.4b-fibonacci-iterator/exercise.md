# Fibonacci iterator

Write an iterator for the Fibonacci numbers and stop the loop with break when a number goes over 1000.

## Hints

- Keep two numbers in __init__: the current Fibonacci number and the next one, starting at 0 and 1.
- __next__ returns the current number and moves both forward: current becomes next, next becomes their sum. Tuple assignment does it in one line.
- The iterator never raises StopIteration, so the for loop must stop itself with break when a number goes over 1000.

## Explanation

An iterator can be endless because it only computes the next value when asked; the loop decides when to stop. Tuple assignment updates both numbers at once, using the old values on the right-hand side. Writing two separate lines (self.current = self.following, then self.following = self.current + self.following) is a classic bug, because the second line already sees the new current.
