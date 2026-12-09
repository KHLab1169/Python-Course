# Keyword arguments and defaults

Passing arguments by name, default values, and mixing positional and keyword arguments.

## Idea

Arguments can be passed in two ways. **Positional** arguments are matched by order: the first value goes to the first parameter. **Keyword** arguments are matched by name: `describe(name="Rex", age=3)`. Names make calls self-explaining, especially when a function takes several numbers or flags: `resize(img, 800, 600, True)` is a puzzle, `resize(img, width=800, height=600, keep_ratio=True)` is not.

A parameter can have a **default value** in the `def` line: `def greet(name, greeting="Hello")`. Callers can leave it out to get the default, or pass a value to override it. Defaults let one function cover the common case with a short call and the special cases with a longer one.

The rules for mixing are simple. In a call, positional arguments come first, then keyword ones. In a definition, parameters without defaults come first, then those with defaults. A parameter can only get one value, so passing it both by position and by name is an error.

## How

- Positional: matched by order. Keyword: `name=value`, matched by name, in any order.
- Defaults: `def f(a, b=2, c=3)`. Leave out `b` and `c` to use the defaults.
- In calls, positional arguments go before keyword arguments.
- In definitions, parameters with defaults go after those without.
- A bare `*` in the parameter list makes the following parameters keyword-only: `def f(a, *, verbose=False)`.
- Defaults are evaluated once, when `def` runs (see the mutable default trap in 6.2).

## Common mistakes

**Positional after keyword in a call.** `f(x=1, 2)` is a SyntaxError. Put positional values first.

**Giving one parameter two values.** `f(1, a=1)` for `def f(a)` raises a TypeError ("got multiple values").

**Defaults before required parameters.** `def f(a=1, b):` is a SyntaxError. Required parameters come first.

**Long lists of positional flags.** `f(True, False, True)` is unreadable. Make them keyword-only with `*`.

## Key points

- Positional arguments match by order; keyword arguments match by name.
- Defaults make parameters optional; callers override only what they need.
- Calls: positional first, then keyword. Definitions: required first, then defaults.
- A bare `*` makes later parameters keyword-only, which keeps calls clear.
