# Examples for A1.7

## Worked example: *args, keyword-only and several returns

Parameters after *prices can only be passed by keyword, which protects tax from being set by accident. Returning two values really returns one tuple that you unpack.

## Example 1: The mutable default trap

Both calls to `add_bad` used the same list, created when the `def` ran, so the second call returned both items (and the first result shows them too, since it is the same list). The `None` default gives every call a fresh list.

## Example 2: A signature that documents itself

The bare `*` makes `method` and `timeout` keyword-only, so passing "POST" positionally is rejected, which protects callers from mixing up arguments. Extra named arguments land in `headers`. `stats` returns a tuple that is unpacked into three names.
