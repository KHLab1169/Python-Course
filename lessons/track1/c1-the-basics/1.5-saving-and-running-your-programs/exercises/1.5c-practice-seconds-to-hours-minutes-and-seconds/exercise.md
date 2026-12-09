# Practice: Seconds to hours, minutes and seconds

Write a program that reads a number of seconds and prints it as hours, minutes and seconds.

Input: one line with a whole number of seconds.

Output: one line in exactly this form: 1 h 1 min 1 s

Examples:
- input 3661 → output 1 h 1 min 1 s
- input 59 → output 0 h 0 min 59 s

Edge cases: 86399 prints 23 h 59 min 59 s; 0 prints 0 h 0 min 0 s.

## Hints

- Same two questions as the warm-up, asked twice. First with hours: how many full hours fit? total // 3600. What is left over? left = total % 3600. For 3661 that is 1 hour and 61 seconds left.
- Now ask the same two questions about the leftover, with minutes: minutes = left // 60 and seconds = left % 60. For 61 that is 1 minute and 1 second.
- Only the leftover moves down to the next step. Then print(hours, "h", minutes, "min", seconds, "s"). Lesson 1.2 has a picture of this ladder.

## Explanation

Each unit comes from the remainder of the bigger one. The common mistake is total // 60 for the minutes, which counts all the minutes (61) instead of the minutes after the last full hour (1).
