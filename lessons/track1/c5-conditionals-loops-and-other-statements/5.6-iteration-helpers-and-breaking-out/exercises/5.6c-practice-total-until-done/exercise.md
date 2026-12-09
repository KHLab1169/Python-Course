# Practice: Total until done

Write a program that reads lines until one of them is done, adds up the lines that are whole numbers, skips any other line with continue, and prints the total.

Input: any number of lines, then a line done.

Output: the total, alone on the last line.

Examples:
- input 3, (empty line), x, 4, done → output 7

Edge cases: done straight away prints 0; lines after done are never read.

## Hints

- while True with break inside is the natural loop when you do not know how many lines will come.
- Check for done first, then skip anything that is not digits with continue.
- Only add after both checks.

## Explanation

break ends the loop when done arrives, so lines after it are never read. continue skips the empty line and x without crashing on int(). Together they keep the loop body flat and readable.
