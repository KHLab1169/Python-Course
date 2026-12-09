# Countdown iterator

Write a Countdown class you can use in a for loop to count down from n to 1.

## Hints

- Store the starting number in __init__; __iter__ returns self.
- __next__ raises StopIteration when the current number drops below 1.
- Otherwise remember the current number, subtract 1 from the stored one, and return the remembered number.

## Explanation

The object keeps its position in self.current between calls to __next__. Raising StopIteration is how an iterator says it has finished, and the for loop handles it for you. A common mistake is returning self.current after subtracting, which produces 4 3 2 1 0 instead of 5 4 3 2 1.
