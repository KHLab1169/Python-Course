# Strict mode

Run mypy --strict on a project and fix every error without Any or # type: ignore.

## Hints

- Run mypy --strict and fix the first error before reading the rest; later ones often disappear.
- json.load returns Any. Assign it to a variable typed object, then check its shape with isinstance before using it.
- When a function can return nothing, make the return type X | None and narrow with an is None check at the call site.

## Explanation

The fix is to stop Any at the boundary: typing the parsed JSON as object forces a real check before use, and after the isinstance tests mypy knows the types. find_user's honest return type, User | None, moves the error to where it belongs, the caller that forgot the missing case. Reaching for cast or # type: ignore hides these bugs instead.

## Checklist

- Run mypy --strict on a project and fix every error without Any or # type: ignore
- mypy --strict reports nothing, with no Any and no # type: ignore
- JSON from json.load is checked with isinstance before use, and Optional values are narrowed
- The code is split into functions with clear names, and has no leftover debug prints
