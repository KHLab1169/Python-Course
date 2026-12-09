# Warm-up: Seconds to minutes and seconds

A warm-up for the next problem: split one number into full groups and what is left over.

Write a program that reads a number of seconds and prints how many full minutes that is and how many seconds are left over.

Input: one line with a whole number of seconds.

Output: one line in exactly this form: 1 min 1 s

Examples:
- input 61 → output 1 min 1 s
- input 125 → output 2 min 5 s

Edge cases: 59 prints 0 min 59 s; 180 prints 3 min 0 s.

Think of marbles packed into bags of 60: // counts the full bags, % counts the marbles left over.

## Hints

- Picture the seconds as marbles packed into bags of 60. How many full bags? That is total // 60.
- How many marbles are left over after filling the bags? That is total % 60.
- Store each answer in a variable, then print them with commas between the pieces: print(minutes, "min", seconds, "s").

## Explanation

// answers "how many full groups?" and % answers "how many are left over?". 125 seconds is 2 full minutes (120 seconds) with 5 left over. Using / instead of // gives 2.0833..., a fraction of a minute instead of whole minutes.
