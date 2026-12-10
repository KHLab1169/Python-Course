# Recursive sum

Write total(numbers) that adds up a list recursively. Then write factorial(n) recursively.

## Hints

- The total of an empty list is 0; that is your base case.
- Otherwise the total is the first item plus the total of the rest: numbers[0] + total(numbers[1:]).
- factorial works the same way: 0! is 1, and n! is n * factorial(n - 1).

## Explanation

Each call works on a smaller list or number until it reaches the base case, then the answers are combined on the way back. Forgetting the base case leads to RecursionError: maximum recursion depth exceeded.
