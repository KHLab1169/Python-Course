# Times table

Print the 7 times table from 1 to 12 with a for loop and range, lined up neatly.

## Hints

- range(1, 13) gives the numbers 1 to 12.
- In the loop, print n and n * 7.
- Use an f-string with widths such as {n:>2} and {n * 7:>3} so the columns line up.

## Explanation

range stops before its end value, so 13 is needed to include 12. Without the widths, the line for 10 would be one character wider than the line for 9 and the table would look ragged.
