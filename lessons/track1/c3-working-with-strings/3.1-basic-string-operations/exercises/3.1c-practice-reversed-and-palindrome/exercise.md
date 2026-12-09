# Practice: Reversed and palindrome

Write a program that reads a word, prints it reversed, then prints whether it reads the same both ways.

Input: one line of text.

Output: two lines: the reversed text, then True or False.

Examples:
- input racecar → output racecar and then True
- input Python → output nohtyP and then False

Edge cases: the check is exact, so Anna prints annA and then False.

## Hints

- A slice with step -1 walks backwards: word[::-1].
- Comparing with == gives True or False directly.
- Do not lower-case: the specification asks for an exact comparison.

## Explanation

Strings are sequences, so slicing with a negative step reverses them without a loop. Following the specification exactly (case-sensitive here) is part of the exercise.
