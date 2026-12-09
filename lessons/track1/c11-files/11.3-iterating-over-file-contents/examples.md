# Examples for 11.3

## Worked example: Three ways to walk through a file

The last style is the one to reach for first: Python reads one line at a time, so it works even for files bigger than your computer's memory.

## Example 1: Counting words in a file, one line at a time

The loop never holds more than one line. Lower-casing and removing punctuation make "The", "the" and "rain," count as the same words. `enumerate` supplies line numbers for messages.

## Example 2: Reading in chunks and a reusable line generator

`matching_lines` is a generator, so it can scan a file of any size and hand out matches one by one, and it closes the file when done. The chunk loop reads at most 256 bytes at a time and stops when `read` returns empty bytes.
