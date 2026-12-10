# Examples for A4.2

## Worked example: Making a class feel built in

Returning NotImplemented, not False or an exception, lets Python try the other operand's method and then fall back cleanly. The list comprehension at the end uses __bool__ to drop the zero amount.

## Example 1: A value type: repr, equality, ordering and arithmetic

`repr` appears inside the list, `str` when printing one value. `__radd__` handles the `0 + Money` that `sum` starts with, `total_ordering` derived `max`'s comparisons from `__lt__`, and `__hash__` lets equal amounts collapse in a set. Returning NotImplemented produced a proper TypeError for `Money + 5`.

## Example 2: A container that works with len, in, indexing and for

`__getitem__` alone made the playlist iterable (Python calls it with 0, 1, 2... until IndexError) and supports slices, here returning a new Playlist. `__contains__` gives case-insensitive `in`, and `__len__` also defines truthiness, so an empty playlist is falsy.
