# Examples for 10.6

## Worked example: Five things the re module does

\d means a digit, \w a letter, digit or underscore, \s any space, and + means one or more. Write patterns as raw strings (r"...") so Python leaves the backslashes alone.

## Example 1: Finding and extracting with patterns

`findall` returns every match; with groups it returns tuples of the groups. Named groups make the code self-explaining. `fullmatch` checks that the whole string has a Canadian postal code shape. `search` returns `None` when nothing matches.

## Example 2: Cleaning and reshaping text with sub and split

`\s+` squeezes runs of spaces into one. The phone pattern makes the brackets and separator optional. Groups let `sub` rearrange dates into year-month-day. `split` breaks on commas or semicolons with any spacing, and a function can compute each replacement.
