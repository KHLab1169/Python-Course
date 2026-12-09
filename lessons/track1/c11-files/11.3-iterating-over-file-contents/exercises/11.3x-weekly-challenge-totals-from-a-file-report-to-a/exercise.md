# Weekly challenge: Totals from a file, report to a file

This challenge mixes chapter 11: reading a file line by line, with, and writing a file.

Write totals(path) and write_report(totals_dict, out_path).

Specification:
- Each line of the input file is name,amount. Skip blank lines and lines starting with #.
- totals returns a dictionary of name: total amount (as a float), adding up repeated names.
- write_report writes one line per name, in alphabetical order, in the form name: 12.50 (two decimals).
- Use with for every file, and UTF-8.

Examples:
- a file with ana,10 / bo,2.5 / ana,5 gives {"ana": 15.0, "bo": 2.5}, and the report is ana: 15.00 then bo: 2.50

Edge cases: spaces around names and amounts are ignored; an empty file gives {} and an empty report.

## Hints

- Loop over the open file; strip each line and continue past blank or # lines.
- line.split(",") gives the name and the amount; float() accepts surrounding spaces.
- For the report, loop over sorted(totals_dict) and write an f-string with :.2f and a newline.

## Explanation

Reading line by line with with keeps memory flat and closes the file even if a line is malformed. Adding to result.get(name, 0.0) is what merges repeated names; assigning would keep only the last amount.
