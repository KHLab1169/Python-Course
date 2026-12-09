# Conditionals, booleans and match

if/elif/else, truthiness, and/or/not, comparison chaining and structural match.

## Idea

Conditionals choose which code runs. `if`/`elif`/`else` tests conditions in order and runs the first block whose condition is **truthy**. Every object has a truth value: `False`, `None`, zero, and empty containers (`""`, `[]`, `{}`, `set()`) are falsy; almost everything else is truthy. So `if items:` means "if the list is not empty", the idiomatic way to write it.

`and` and `or` **short-circuit** and return one of their operands, not necessarily `True` or `False`: `a or b` returns `a` if it is truthy, else `b`. That makes `name = given or "anonymous"` a common default idiom (careful: it also replaces `0` and `""`). Comparisons **chain**: `0 <= x < 10` means `0 <= x and x < 10`, evaluating `x` once.

Python 3.10 added **structural pattern matching**: `match` compares a value against **patterns** that can check shape and extract parts at the same time: literals, sequences like `[x, y]`, mappings like `{"type": "click", "pos": (x, y)}`, class patterns like `Point(x=0)`, alternatives with `|`, and guards with `if`. It shines for commands, parsed data and messages; for simple value checks an `if` or a dictionary is still clearer.

## How

- Falsy: `False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`; everything else truthy by default.
- `x if cond else y` is the conditional expression.
- Use `is None` / `is not None` for None checks, not `==`.
- `match value:` with `case pattern:` blocks; `case _:` is the catch-all.
- Patterns capture names: `case ["move", x, y]:` binds x and y.
- Add guards: `case [x, y] if x == y:`.

## Common mistakes

**`if x == None` or `if x == True`.** Use `is None`, and just `if x`.

**`value or default` when 0 or "" are valid.** Use `default if value is None else value`.

**Using a bare name as a constant in `case`.** `case RED:` captures anything into a new variable `RED`. Use dotted names (`Color.RED`) or literals.

## Key points

- Empty containers, zero and None are falsy.
- `and`/`or` short-circuit and return an operand.
- Comparisons chain: `a < b < c`.
- `match` checks shape and captures parts; mind guards and the capture trap.
