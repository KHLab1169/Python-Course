# Recap: Lists and tuples

## Summary

- Lists and tuples are sequences: ordered collections you read by position, starting from 0.
- Negative indices count from the end, and slices [start:end:step] take a part of a sequence.
- +, *, in, len, min and max work on every kind of sequence, strings included.
- Lists can change: assign to positions or slices, delete with del, and use methods such as append, pop and sort.
- Tuples cannot change, which makes them a good fit for values that belong together, like coordinates.

## Functions

| Call | What it does |
| --- | --- |
| len(seq) | Returns the number of items in a sequence. |
| min(seq), max(seq) | Return the smallest or largest item. |
| list(seq) | Makes a list from any sequence. |
| tuple(seq) | Makes a tuple from any sequence. |
| del seq[i] | Deletes an item or a slice from a list. |
| list.append(x) | Adds x to the end of the list. |
| list.extend(seq) | Adds every item of seq to the end. |
| list.insert(i, x) | Inserts x before position i. |
| list.pop(i) | Removes and returns the item at i (the last by default). |
| list.remove(x) | Removes the first item equal to x. |
| list.count(x) | Counts how many items equal x. |
| list.index(x) | Returns the position of the first item equal to x. |
| list.reverse() | Reverses the list in place. |
| list.sort(key, reverse) | Sorts the list in place. |
| sorted(seq) | Returns a new sorted list, leaving the original alone. |

## Next

Chapter 3 looks closely at strings, the sequence you will use most, and shows how to format text neatly.
