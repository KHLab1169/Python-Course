# Safe version

Write add_item(items, item) that returns a new list instead of changing the one passed in.

## Hints

- Do not call append on the parameter; that would change the caller's list.
- items + [item] builds a brand new list.
- Return that new list, then print both the original and the result.

## Explanation

+ on two lists creates a new list, so the caller's list is left alone. items + item would fail because you can only add a list to a list; wrapping item in brackets makes it a one-item list.
