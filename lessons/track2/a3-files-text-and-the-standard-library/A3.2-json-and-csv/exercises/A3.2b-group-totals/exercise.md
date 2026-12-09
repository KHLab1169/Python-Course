# Group totals

Read a sales CSV and print the total per region, largest first, using csv.DictReader.

## Hints

- Read with csv.DictReader and add float(row['amount']) into a running total for row['region'].
- A defaultdict(float) saves you from checking whether a region has been seen yet.
- sorted(totals.items(), key=lambda kv: kv[1], reverse=True) gives largest first.

## Explanation

Summing in a single pass keeps memory proportional to the number of regions, not the number of rows. Since Python 3.7 dicts keep insertion order, so building a dict from the sorted pairs preserves the ranking. A frequent bug is summing the strings themselves, which concatenates instead of adding; convert with float() first.
