# Examples for A6.5

## Worked example: Unpacking, walrus and a few itertools

Starred unpacking always produces a list, even when it captures nothing. chain and product replace nested loops without building intermediate lists.

## Example 1: groupby, pairwise, accumulate and batched

After sorting by day, `groupby` produced one group per day; on unsorted text it grouped only neighbouring letters, so "a" appears twice. `pairwise` gave day-to-day changes, `accumulate` with `max` a running maximum, and `batched` fixed-size chunks with a shorter last one.

## Example 2: Walrus, merging with **, and match on dicts and classes

The walrus operator matched each line once and reused the result, so the regex did not run twice. `**` merged dictionaries with later keys winning. The mapping patterns ignore extra keys, the class pattern checks attributes, and the guard handles a condition the pattern cannot express.
