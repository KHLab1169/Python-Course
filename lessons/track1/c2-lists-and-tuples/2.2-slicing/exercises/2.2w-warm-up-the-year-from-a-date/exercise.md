# Warm-up: The year from a date

A warm-up for the next problem: cut one piece out of a string with a slice.

Write a program that reads a date written as YYYY-MM-DD and prints only the year.

Input: one line such as 2026-12-04.

Output: the four digits of the year.

Examples:
- input 2026-12-04 → output 2026
- input 1999-01-31 → output 1999

Edge cases: 0007-05-05 prints 0007 (it is text, so the zeros stay).

## Hints

- Number the marks between the characters, starting at 0: in 2026-12-04 the year sits between mark 0 and mark 4.
- A slice takes what lies between two marks: date[0:4]. Leaving out the start means "from the beginning", so date[:4] is the same.
- print(date[:4]). The animation in this lesson shows a slice as the part between two marks.

## Explanation

date[:4] runs from the start up to mark 4, so it holds 4 characters, the year. Keep it as text: int() would turn 0007 into 7. The next problem cuts out the month and the day the same way and glues the pieces back together in a new order.
