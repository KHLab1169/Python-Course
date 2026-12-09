# Report

Show the top 10 error messages, the error rate per hour and the busiest minute.

## Hints

- Use three Counters: error messages, errors per hour and lines per minute. A fourth counts all lines per hour so you can compute a rate.
- Build hour keys from the date plus the first two characters of the time, and minute keys from the first five.
- Counter.most_common(10) gives the top messages; most_common(1) gives the busiest minute.

## Explanation

A rate needs a denominator, so the code counts every line per hour alongside the errors. Keeping analyze (returns data) separate from print_report (formats it) means the same result can later be printed as text or dumped as JSON. Keys built from string slices of a fixed-width timestamp are cheap and sort correctly as text.
