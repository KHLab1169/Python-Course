# Fibonacci list

Write fibs(n) that returns a list of the first n Fibonacci numbers. Add a docstring and read it back with help().

## Hints

- Start with the list [0, 1] and keep adding the sum of the last two items.
- A while loop that runs while len(result) < n works well. result[-1] and result[-2] are the last two items.
- Return result[:n] so that fibs(1) and fibs(0) also give the right answer. Put a triple-quoted docstring on the first line of the body.

## Explanation

The docstring describes what the function does, and help() displays it along with the parameter names. Slicing the result at the end is a small trick that makes the small cases correct without extra if statements. Without the slice, fibs(1) would wrongly return two numbers.
