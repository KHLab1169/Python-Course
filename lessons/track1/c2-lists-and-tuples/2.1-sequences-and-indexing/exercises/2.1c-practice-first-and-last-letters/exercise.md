# Practice: First and last letters

Write a program that reads a word and prints its first and last characters, separated by a space.

Input: one line with at least one character.

Output: one line with the first character, a space and the last character.

Examples:
- input Python → output P n
- input racecar → output r r

Edge cases: a single character prints it twice: x prints x x.

## Hints

- Positions start at 0, so the first character is word[0].
- word[-1] is the last character, whatever the length.
- print() with two values puts one space between them.

## Explanation

Negative indices count from the end, so word[-1] works for any length. word[len(word)] would be one past the end and raise an IndexError.
