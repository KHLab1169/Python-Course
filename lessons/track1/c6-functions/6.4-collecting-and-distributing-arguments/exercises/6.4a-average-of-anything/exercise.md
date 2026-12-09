# Average of anything

Write average(*numbers) that works with any number of arguments and returns 0 when there are none.

## Hints

- def average(*numbers): collects all arguments into a tuple called numbers.
- An empty tuple counts as false, so if not numbers: catches the no-argument case.
- Otherwise return sum(numbers) / len(numbers).

## Explanation

*numbers turns however many arguments you pass into one tuple. Without the empty check, average() would divide by zero and crash. Note that average([4, 8, 6]) passes one list rather than three numbers; average(*[4, 8, 6]) spreads it.
