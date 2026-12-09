# List methods

append, count, extend, index, insert, pop, remove, reverse and sort, plus sorted() and sorting with key and reverse.

## Idea

A **method** is a function that belongs to a value and works on it. You call it with a dot: `nums.append(4)`. Lists come with a dozen methods for adding, finding, removing and ordering items, and knowing them saves you from writing loops for common jobs.

Most list methods **change the list in place and return `None`**. That is a deliberate signal from Python: "I changed the list you already have; there is no new list to hand back." It is why `nums = nums.sort()` leaves you with `None`. When you want a new, sorted list and keep the original, use the built-in function `sorted(nums)` instead.

Sorting can be customised. `reverse=True` sorts from largest to smallest. `key=` takes a function that is applied to each item to decide its order: `key=len` sorts words by length, `key=str.lower` sorts text ignoring upper and lower case.

## How

- Add: `append(x)` one item at the end; `extend(seq)` several items; `insert(i, x)` at a position.
- Remove: `pop()` removes and returns the last item, `pop(i)` the one at `i`; `remove(x)` removes the first equal item.
- Find: `index(x)` gives the first position of `x` (ValueError if missing); `count(x)` how many times it appears.
- Order: `sort()` and `reverse()` change the list and return `None`; `sorted(seq)` and `reversed(seq)` give new results.
- `sort(key=..., reverse=True)`: the key function decides what to compare.

## Common mistakes

**Writing `lst = lst.sort()`.** The list becomes `None`. Write `lst.sort()` on its own line, or `lst = sorted(lst)`.

**Using `append` to add several items.** `nums.append([4, 5])` adds one item, a list. Use `nums.extend([4, 5])`.

**Calling `index` or `remove` for something that is not there.** Both raise a ValueError. Check with `in` first.

**Sorting mixed types.** `[3, "a"].sort()` raises a TypeError: Python will not guess how to order numbers and text.

## Key points

- `append`, `extend` and `insert` add; `pop` and `remove` take away; `index` and `count` look things up.
- Methods that change the list return `None`; `sorted()` returns a new list.
- `key=` chooses what to sort by; `reverse=True` sorts largest first.
- Check with `in` before `index` or `remove` to avoid a ValueError.
