# Number the lines

Write a copy of a file with every line numbered without loading it all into memory.

## Hints

- You need two files open at once: one to read and one to write. A single with statement can open both.
- enumerate(source, start=1) gives you the line number and the line together.
- Each line already ends with a newline, so write f'{n:>4}  {line}' without adding another.

## Explanation

Reading and writing one line at a time means only one line is in memory at a time. The format spec {n:>{width}} right-aligns the number in a column whose width is itself a variable. A common mistake is writing to the file you are reading from, which destroys it; always write to a new path and rename afterwards if you need to replace the original.
