# Warm-up: Remove the spaces

A warm-up for the next problem: clean up text with replace.

Write a program that reads a line and prints it with every space removed.

Input: one line, for example a phone number typed with spaces.

Output: the same text with no spaces.

Examples:
- input 555 123 4567 → output 5551234567
- input a b c → output abc

Edge cases: text without spaces is printed unchanged; spaces at the start and end go too.

## Hints

- replace swaps one piece of text for another everywhere it appears: text.replace(old, new).
- To remove something, replace it with the empty string "": raw.replace(" ", "").
- print(raw.replace(" ", "")). strip() is not enough: it only removes spaces at the two ends.

## Explanation

replace returns a new string with every match swapped; the original is unchanged, because strings never change in place. The next problem chains two replace calls, for spaces and dashes, then checks what is left.
