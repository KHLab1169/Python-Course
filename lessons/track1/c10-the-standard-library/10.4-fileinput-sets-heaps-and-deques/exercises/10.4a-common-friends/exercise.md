# Common friends

Given two lists of friends, use sets to print who is in both, who is only in the first, and everyone together.

## Hints

- Turn each list into a set with set(...). Sets have no duplicates and no order.
- & gives the names in both sets, - gives names only in the first, and | joins them.
- Sets print in an unpredictable order, so wrap each result in sorted() before printing.

## Explanation

Set operations do in one symbol what would take a loop with lists. Remember that {} on its own makes an empty dictionary, not an empty set; use set() for that.
