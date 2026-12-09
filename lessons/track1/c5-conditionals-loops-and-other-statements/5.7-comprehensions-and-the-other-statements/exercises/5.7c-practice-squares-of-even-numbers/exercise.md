# Practice: Squares of even numbers

Write a program that reads a line of whole numbers separated by spaces and prints a list of the squares of the even ones, built with a list comprehension.

Input: one line of numbers separated by spaces.

Output: the list.

Examples:
- input 1 2 3 4 → output [4, 16]
- input 10 7 0 → output [100, 0]

Edge cases: an empty line prints []; negative even numbers count: -2 prints [4].

## Hints

- input().split() gives the pieces (lesson 3.4); int() turns each into a number.
- The filter goes at the end of the comprehension: if n % 2 == 0.
- n * n (or n ** 2) is the square.

## Explanation

A comprehension with a condition filters and transforms in one readable line. Note that 0 is even, and -2 % 2 is 0 in Python, so both are kept.
