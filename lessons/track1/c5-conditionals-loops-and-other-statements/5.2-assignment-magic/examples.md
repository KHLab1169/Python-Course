# Examples for 5.2

## Worked example: Several assignments in one line

Unpacking needs exactly as many names as values, unless one name has a star to collect the rest. a += 5 is short for a = a + 5 and works with any operator.

## Example 1: Swapping and unpacking a record

The swap builds the pair `(b, a)` first and then unpacks it. Unpacking the record names each field, which makes the next line read like a sentence. Three values into two names raises a ValueError.

## Example 2: Stars, chains and running totals

The starred name gathers everything between the first and last values. `_` is the usual name for values you do not need. `+=` keeps a running total. Chained assignment gave both names the same list, so appending through `a` shows in `b`.
