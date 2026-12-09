# Creating functions

Why functions save work, def, calling, return values, functions that return nothing (None), and docstrings.

## Idea

A **function** packages a piece of work under a name so you can use it again without rewriting it. You define it once with `def`, then **call** it as often as you like. Functions are how programs stay short and readable: instead of twenty lines that work out a discount, you write `discounted(price)` and the reader knows what happens.

A function can take inputs (its **parameters**) and give back a result with `return`. `return` does two things: it hands a value back to the caller and it ends the function immediately. A function that reaches its end without `return` (or with a bare `return`) gives back `None`. That is the difference between **returning** a value, which the caller can store, print or compute with, and **printing** it, which only shows text on the screen.

The first line inside a function can be a **docstring**: a string that says what the function does. `help(function)` shows it, editors display it as a tooltip, and it reminds future readers (including you) what the function promises.

## How

- `def name(param1, param2):` then an indented body. Calling it: `name(value1, value2)`.
- `return value` sends a result back and stops the function. Without `return`, the result is `None`.
- A function must be defined (its `def` must have run) before it is called.
- Put a docstring in triple quotes as the first line of the body; `help(name)` shows it.
- Name functions with verbs or clear descriptions: `area_of_circle`, `is_valid_email`.
- Prefer returning values over printing inside the function: the caller can always print the result.

## Common mistakes

**Printing instead of returning.** If a function prints its result, `total = add(2, 3)` gives `None`. Return the value and let the caller print it.

**Forgetting the brackets when calling.** `fahrenheit` without `(30)` is the function itself, not a temperature.

**Code after `return` in the same block.** It never runs. Move it before the `return`.

**Calling a function above its `def`.** Python runs top to bottom, so the call raises a NameError. Define first, call later (or call from inside another function that runs later).

## Key points

- `def` creates a function; calling it runs its body with the given arguments.
- `return` gives a value back and ends the function; no `return` means `None`.
- Return results rather than printing them, so callers can reuse them.
- A docstring explains what the function does and is shown by `help()`.
