# Practice: The longest line

Write longest_line(path) that returns the line number and text of the longest line in a file.

Specification:
- Return a tuple (line_number, text), counting lines from 1, with the newline removed from text.
- If several lines tie, return the first.
- An empty file returns None.
- Use a with statement so the file is always closed.

Examples:
- for a file with the lines "tea", "biscuits" and "jam", the result is (2, "biscuits")

Edge cases: an empty file returns None; ties return the earliest line.

## Hints

- enumerate(f, start=1) gives line numbers from 1 while looping over the file.
- Strip the newline before comparing lengths, so the last line is not short-changed.
- Only replace the best line when the new one is strictly longer, so ties keep the first.

## Explanation

Looping over the file with enumerate reads one line at a time and numbers it for free. Comparing with > rather than >= keeps the first of equal lines, and stripping the newline first keeps the comparison fair for a last line with no newline.
