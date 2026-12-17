# Read the data

Write a function that reads a CSV of dates and values into two lists, skipping comment lines that start with #.

Call it `read_series(path)`. It returns the dates and the values.

## Hints

- Open the file with a with statement and give the file object to csv.reader, which yields each row as a list of strings.
- Skip a row when it is empty or when its first cell starts with '#'. Use continue to jump to the next row.
- Append row[0] to a dates list and float(row[1]) to a values list, then return both lists as a tuple.

## Explanation

Returning two lists keeps the data in the shape matplotlib wants: one list for the x axis and one for the y axis. newline='' is what the csv documentation recommends when opening files for csv. A common mistake is forgetting float(), which leaves the values as text and makes the chart treat them as labels.

## Checklist

- Write a function that reads a CSV of dates and values into two lists, skipping comment lines that start with #
- Rows that are empty or start with # are skipped
- The values come back as floats, not strings
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
