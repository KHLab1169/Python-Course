# Ranked table

Given a list of names and a list of scores, print a ranked, column-aligned table using enumerate(start=1) and zip.

## Hints

- zip(scores, names) gives (score, name) pairs, and sorted() on tuples compares the first item first.
- Sort the pairs with reverse=True so the highest score comes first.
- Loop with enumerate(pairs, start=1) and pad columns with format specs like :<10 and :>5.

## Explanation

Putting the score first in each pair means a plain sorted() ranks by score. The column width is computed from the longest name, and a nested format spec such as :<{width} uses it. enumerate(start=1) gives human ranks without any manual counter.
