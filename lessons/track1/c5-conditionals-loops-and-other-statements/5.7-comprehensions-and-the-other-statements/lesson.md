# Comprehensions and the other statements

List, set and dictionary comprehensions, and the statements pass, del, exec and eval (with a warning about eval).

## Idea

A **comprehension** builds a new list, set or dictionary from another collection in one readable line. `[x * 2 for x in nums]` means "a list of x * 2 for every x in nums". It replaces the common three-line pattern of making an empty list, looping, and appending. Add an `if` at the end to keep only some items: `[w for w in words if len(w) > 3]`.

The same idea works with curly brackets: `{len(w) for w in words}` builds a **set** (duplicates removed) and `{w: len(w) for w in words}` builds a **dictionary**. Comprehensions are fast and clear for simple transformations; when the logic grows past one condition, a normal loop is easier to read.

This lesson also covers a few small statements. `pass` does nothing and fills a block you will write later. `del` removes a name (or a list item or dictionary key). `eval` runs a string as a Python expression and `exec` runs a string of statements. They are powerful but dangerous: running text from a user means running any code they type, so avoid them, and never use them on input you do not control.

## How

- List: `[expression for item in iterable]`; filtered: `[expr for item in iterable if condition]`.
- Set: `{expr for item in iterable}`. Dictionary: `{key_expr: value_expr for item in iterable}`.
- Several `for` parts nest left to right: `[(x, y) for x in a for y in b]`.
- `pass` is an empty statement for blocks that must not be empty.
- `del name` removes the name; `del lst[i]` and `del d[key]` remove items.
- `eval("2 + 3")` evaluates an expression; `ast.literal_eval` safely reads literals such as `"[1, 2]"`. Avoid `eval` and `exec` on untrusted text.

## Common mistakes

**Cramming too much into one comprehension.** Two conditions and a nested loop in one line is hard to read. Use a regular loop.

**Using a comprehension only for its side effects.** `[print(x) for x in items]` builds a useless list. Write a `for` loop.

**Expecting `{}` to be an empty set.** It is an empty dictionary. An empty set is `set()`.

**Calling `eval(input())`.** A user can type code that deletes files. Convert with `int()` or `float()`, or use `ast.literal_eval`.

## Key points

- Comprehensions build lists, sets and dictionaries in one line, with an optional `if` filter.
- Prefer a normal loop when the logic gets complicated.
- `pass` fills empty blocks; `del` removes names and items.
- Avoid `eval` and `exec`; use `ast.literal_eval` to read data from text.
