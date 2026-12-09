# Weekly challenge: Top three scores

This challenge mixes chapter 2: lists, sorting, slicing and indexing.

Write a program that reads five whole-number scores, one per line, then prints the three highest from highest to lowest, and then the lowest score.

Input: five lines, each a whole number.

Output: two lines: the top three as a list, then lowest: and the lowest score.

Examples:
- 40, 90, 12, 85, 70 print [90, 85, 70] and lowest: 12

Edge cases: equal scores both count, so 5, 5, 5, 1, 9 print [9, 5, 5] and lowest: 1.

## Hints

- Read each score with int(input()) and append it to a list.
- After scores.sort() the smallest is at index 0 and the largest at the end.
- scores[::-1] reverses the list; then [:3] takes the first three.

## Explanation

Sorting once answers both questions: the end of the list holds the top scores and index 0 the lowest. Forgetting int() sorts the scores as text, so "9" would beat "85".
