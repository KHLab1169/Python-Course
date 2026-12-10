# Examples for P7.3

## Worked example: Escaping text and working out a page offset

Escaping swaps the characters HTML cares about for harmless codes, so the browser shows them instead of obeying them. Templates do this for you automatically. Page 3 of a 10-per-page list starts after 20 items.

## Example 1: Escaping and page arithmetic

After escaping, the script is just visible text. Forty-seven threads at twenty per page make three pages, skipping 0, 20 and 40 rows.

## Example 2: Validation and one page of threads

All problems are reported at once, so the person can fix everything in one go; a good post gives an empty list. With newest first, page 3 holds the oldest seven threads; the database returned only those rows.
