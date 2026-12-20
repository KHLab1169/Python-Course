# Validate at the boundary

Check data once, where it enters your program, so the rest of the code can trust it: validating dataclasses, clear error messages, and reporting every problem at once.

## Idea

Data from outside your program can't be trusted: form fields, JSON from an API, rows of a CSV, environment variables, a config file someone edited by hand. If every function re-checks its arguments "just in case", checks get duplicated, forgotten, or done slightly differently in each place. The better design is to validate at the **boundary**, where data enters, and to represent valid data with a type whose very existence means "this has been checked".

A dataclass with a `__post_init__` method does this with the standard library alone. `__post_init__` runs right after the generated `__init__`, so it can check each field and raise `ValueError` if anything is wrong. An object that was created is therefore valid; with `frozen=True` it also stays valid, because nobody can change a field afterwards. Functions that take an `Order` no longer need to ask whether the quantity is positive.

Good validation errors say **which field** is wrong and **why**, in words the person who sent the data can act on: "quantity: must be between 1 and 1000, got 0", not "invalid input". Watch for Python's own surprises too: `bool` is a subclass of `int`, so `isinstance(True, int)` is true, and a check for "a whole number" has to rule booleans out explicitly.

When a person fills in a form, stopping at the first error is frustrating: they fix one field, submit, and find the next. For input from people, collect **every** problem and report them together. For internal invariants, failing fast on the first is fine.

## How

- `@dataclass(frozen=True)` plus `def __post_init__(self):` that raises `ValueError("field: problem")`.
- Whole numbers: `isinstance(x, int) and not isinstance(x, bool)`.
- Money: `Decimal`, never `float`; `price.as_tuple().exponent >= -2` means at most two decimal places.
- Formats: `re.fullmatch(r"[A-Z]{3}-\d{4}", sku)`; `fullmatch`, not `match`, so nothing extra can follow.
- Every error at once: append messages to a list, and raise or return them together at the end.

## Common mistakes

**Validating deep inside the program.** By then nobody knows where the bad value came from. Validate where it enters.

**Messages without the field name.** "must be positive" doesn't say what must be positive.

**Forgetting that `True` is an `int`.** `quantity=True` passes an `isinstance(q, int)` check.

**`re.match` for a whole value.** It only anchors at the start: `"ABC-1234xyz"` matches `ABC-\d{4}`.

## Key points

- Validate once, at the boundary; make valid data a type.
- `__post_init__` plus `frozen=True` gives objects that are valid for their whole life.
- Name the field and the reason in every error.
- People get every error at once; internal checks can stop at the first.
