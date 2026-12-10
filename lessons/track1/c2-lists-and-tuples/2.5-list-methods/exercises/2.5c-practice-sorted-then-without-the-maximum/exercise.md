# Practice: Sorted, then without the maximum

Write a program that reads five whole numbers, sorts them with the sort method, prints the list, removes the largest with pop(), and prints the list again.

Input: five lines, each a whole number.

Output: two lines: the sorted list, then the list without its largest number.

Examples:
- 3, 9, 1, 7, 5 print [1, 3, 5, 7, 9] and then [1, 3, 5, 7]

Edge cases: duplicates stay: 2, 2, 2, 1, 2 print [1, 2, 2, 2, 2] and then [1, 2, 2, 2].

## Hints

- Convert each line with int(), or the numbers sort as text ("10" before "9").
- numbers.sort() changes the list itself and returns None.
- After sorting, the largest number is last, and pop() removes the last item.

## Explanation

Sorting first puts the maximum at the end, where pop() removes it in one step. Sorting text instead of numbers is the usual trap: as text, "-5" and "10" sort in surprising places.
