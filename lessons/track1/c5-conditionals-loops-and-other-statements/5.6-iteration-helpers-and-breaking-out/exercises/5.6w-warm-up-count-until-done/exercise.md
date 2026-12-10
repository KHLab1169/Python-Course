# Warm-up: Count until done

A warm-up for the next problem: keep reading lines until a stop word, then use break.

Write a program that reads lines one at a time until it reads done, then prints how many lines came before done.

Input: any number of lines, then a line with done.

Output: how many lines came before done.

Examples:
- input apple, pear, done (one per line) → output 2
- input done → output 0

## Hints

- while True: repeats forever, so something inside the loop has to stop it.
- Read a line at the top of the loop. If it is "done", break leaves the loop straight away.
- Only after that check, add 1 to count. print(count) goes after the loop, not inside it.

## Explanation

Checking for done before counting keeps done itself out of the count. This read, check, then work pattern is the core of the next problem, which adds up numbers and skips lines that aren't numbers with continue.
