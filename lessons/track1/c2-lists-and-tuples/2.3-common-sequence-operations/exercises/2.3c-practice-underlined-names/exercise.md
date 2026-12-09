# Practice: Underlined names

Write a program that reads a first name and a last name, then prints the full name between two lines of dashes exactly as long as the full name.

Input: two lines, the first name and the last name.

Output: three lines: dashes, the full name (first and last separated by one space), dashes again.

Examples:
- Ada and Lovelace print ------------, Ada Lovelace, ------------
- Al and Gore print ------, Al Gore, ------

Edge cases: the dashes count the space between the names.

## Hints

- Build the full name first, with a space in the middle.
- "-" * n repeats the dash n times.
- Use len() of the full name, so the space counts.

## Explanation

Multiplying a string repeats it, and len() of the joined name includes the space, so the dashes line up exactly. Measuring the two names separately would be one dash short.
