# Sorting and key functions

sorted vs list.sort, key functions, operator.itemgetter, stability and reverse.

## Idea

`sorted(iterable)` returns a **new** sorted list from any iterable; `list.sort()` sorts a list **in place** and returns `None` (so `x = items.sort()` sets `x` to None, a classic bug). Both accept `reverse=True` and, most importantly, a **key function**: a function called once per item whose result is used for comparing. `sorted(words, key=len)` sorts by length; `key=str.casefold` sorts case-insensitively.

For records, `operator.itemgetter("year")` and `operator.attrgetter("name")` build key functions for dictionaries and objects, and a key that returns a **tuple** sorts by several fields at once: `key=lambda b: (b["author"], -b["year"])` sorts by author, then newest first.

Python's sort is **stable**: items that compare equal keep their original order. That allows sorting by several fields in passes, from the least important to the most important, which is handy when one field must be descending and another ascending but you cannot negate it (strings). Related tools: `min` and `max` take the same `key`, and `heapq.nlargest(n, items, key=...)` finds the top few without sorting everything.

## How

- `sorted(it, key=..., reverse=...)` returns a list; `lst.sort(...)` returns None.
- Keys: `len`, `str.casefold`, `itemgetter("field")`, `attrgetter("attr")`, or a `lambda`.
- Multi-field: return a tuple; negate numbers for descending within ascending.
- Stability: sort by the secondary field first, then by the primary.
- `min`/`max(..., key=...)`; `heapq.nlargest(3, items, key=...)` for top-N.
- Sort dict items by value: `sorted(d.items(), key=itemgetter(1))`.

## Common mistakes

**`items = items.sort()`.** That sets `items` to None. Use `sorted` or call `sort()` on its own line.

**Negating strings for descending order.** It does not work. Use stable passes with `reverse=True`.

**Sorting the whole list to get the top three.** `heapq.nlargest` or `max` is simpler and faster for big data.

## Key points

- `sorted` returns a new list; `list.sort` sorts in place and returns None.
- Key functions decide what is compared; tuples sort by several fields.
- The sort is stable, so multi-pass sorting works.
- `min`, `max` and `heapq.nlargest` take the same key functions.
