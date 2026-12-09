# Changing lists

The list() function, changing items by index, deleting with del, and replacing, inserting or deleting several items at once with slice assignment.

## Idea

Lists are the sequence you can **change** after creating it, which makes them the everyday workhorse of Python. You can replace an item by assigning to its index, remove items with `del`, and even replace a whole slice with something of a different length.

`list(...)` builds a list from any sequence, such as the characters of a string: `list("abc")` is `['a', 'b', 'c']`. This is useful because strings cannot be changed: turn the text into a list, change the list, then join it back.

**Slice assignment** is the powerful one. `nums[1:3] = [7, 8, 9]` removes the two items at positions 1 and 2 and puts three new items in their place, so the list grows. Assigning an empty list to a slice deletes it, and assigning to an empty slice like `nums[2:2]` inserts without removing anything.

## How

- `lst[i] = value` replaces one item. The index must exist.
- `del lst[i]` removes one item; `del lst[a:b]` removes a slice. Later items move up.
- `lst[a:b] = other` replaces that slice with the items of `other`, whatever its length.
- `lst[i:i] = [x, y]` inserts at position `i`; `lst[a:b] = []` deletes.
- `list(seq)` makes a new list from a string, tuple or range.
- Assigning a list to a second name does **not** copy it: both names refer to the same list. Use `lst[:]` or `lst.copy()` for a copy.

## Common mistakes

**Thinking `b = a` copies a list.** Both names point to one list. Use `b = a.copy()` or `b = a[:]`.

**Assigning past the end.** `lst[10] = "x"` on a short list raises an IndexError. Use `append` to add at the end.

**Assigning a string to a slice.** `lst[0:1] = "hello"` inserts five separate letters. Wrap it: `lst[0:1] = ["hello"]`.

**Deleting while looping over the same list.** Items move up and get skipped. Loop over a copy (`for x in lst[:]`) or build a new list.

## Key points

- Lists can be changed: assign to an index, `del` an item or slice, or assign to a slice.
- Slice assignment can grow, shrink, insert into or delete from a list.
- `list(seq)` turns any sequence into a new list.
- `b = a` shares the list; `a[:]` or `a.copy()` copies it.
