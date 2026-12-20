# Parse, don't validate

Turn raw input (strings, dictionaries, nested JSON) into typed objects in one step, with coercion rules you choose and error messages that point at the exact place.

## Idea

Validation answers "is this OK?" and hands back the same loose data: a dictionary of strings that every later function must still interpret. **Parsing** answers "what is this?" and hands back something new and precise: a `Config` with an `int` port and a `bool` debug flag, or an error. The slogan "parse, don't validate" means: do the conversion once, at the boundary, and from then on pass around only the parsed type.

Parsing needs **coercion rules**, and they should be deliberate. Input from environment variables, query strings and CSV files is all text, so `"8080"` should become `8080` and `"true"` should become `True`. But `"yes please"` shouldn't become `True` just because it is a non-empty string, and `bool("false")` is `True` in Python, which is exactly the kind of accident a parser exists to prevent. Write the accepted spellings down explicitly.

Decide, too, what happens to keys you don't expect. Silently ignoring them hides typos: a config with `"prot": 9000` would quietly run on the default port. Rejecting unknown keys turns that typo into an error message.

Nested data needs **paths** in its errors. "quantity: must be at least 1" is useless in an order with twenty items; "items[3].quantity: must be at least 1" points straight at the problem. Build the path as you descend: the parser for an item receives the prefix `items[3]` from the parser for the order.

## How

- A `parse_x(raw) -> X` function (or a `X.from_dict` classmethod) that returns the typed object or raises.
- Explicit coercions: `int(text)` inside `try`; booleans from a fixed set like `{"true", "1", "yes"}` and `{"false", "0", "no"}`.
- Defaults for optional keys; `set(raw) - KNOWN` for unknown ones.
- Collect all problems, then raise one exception carrying the list (a small `ParseError(Exception)` class with an `errors` attribute).
- Nested: pass a path prefix down: `f"items[{i}].quantity: ..."`.

## Common mistakes

**`bool(text)`.** Every non-empty string is truthy, including `"false"` and `"0"`.

**Passing raw dictionaries around after checking them.** Every function then re-interprets the strings. Parse into a dataclass once.

**Ignoring unknown keys.** Typos become silent defaults.

**Errors without a path in nested data.** The reader has to guess which of many items is wrong.

## Key points

- Parse raw input into precise types once, at the boundary.
- Write coercion rules down explicitly, especially for booleans.
- Reject unknown keys, so typos surface.
- Give nested errors a path like `items[3].quantity`.
