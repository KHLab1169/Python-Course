# Practice: Minutes in some days

The first line of the program is written for you: it reads a whole number of days. (Lesson 1.3 explains input() and int(); for now, use the line as it is.) Add the line that prints how many minutes that is.

Input: one line with a whole number of days.

Output: the number of minutes, alone on the last line.

Examples:
- input 365 → output 525600
- input 1 → output 1440

Edge cases: 0 days prints 0.

## Hints

- The starter's first line already gives you days as a number. A day has 24 hours and an hour has 60 minutes.
- Multiply them all: days * 24 * 60.
- print(days * 24 * 60). Print only the number, so it ends up on the last line.

## Explanation

int() turns the typed text into a number, then one multiplication does the work. Forgetting int() is the classic mistake: "365" * 1440 repeats the text instead of multiplying.
