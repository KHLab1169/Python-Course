# Functions and modules

Calling built-in functions such as abs, round and pow, importing modules like math, and using from ... import. A first look at cmath for square roots of negative numbers.

## Idea

A **function** is a named piece of code that does one job. You **call** it by writing its name followed by brackets, with the values it needs (its **arguments**) inside: `abs(-5)` gives `5`. Some functions give a value back (they **return** it); others, like `print`, do something and return nothing useful.

Python comes with a set of **built-in** functions that are always available: `abs`, `round`, `pow`, `len`, `max`, `min`, `int`, `float`, `print` and more. Many other tools live in **modules**, which are files of extra functions you load when you need them. `import math` loads the `math` module; after that you write `math.sqrt(16)`, the module name, a dot, then the function. This keeps names organised: `math.floor` cannot clash with a `floor` of your own.

`from math import sqrt` copies just one name into your program so you can write `sqrt(16)` directly. That saves typing but makes it less obvious where the name came from, so use it for a few well-known names only.

`type(x)` tells you what kind of value you have: `type(3)` is `int`, `type(2.5)` is `float` and `type("hi")` is `str`. It is a quick way to check what a function gave you back.

## How

- Call a function with `name(arguments)`. Several arguments are separated by commas: `round(3.14159, 2)`.
- Built-ins need no import: `abs`, `round`, `pow`, `max`, `min`, `len`, `int`, `float`, `str`, `print`, `input`, `help`.
- `import math` then `math.name(...)`. `from math import name` then `name(...)`.
- `math.floor` rounds down, `math.ceil` rounds up, `math.sqrt` is the square root, `math.pi` is a value (no brackets, it is not a function).
- `math.sqrt(-1)` raises an error; `cmath.sqrt(-1)` gives the complex number `1j`.
- `help(math.ceil)` or `dir(math)` at the prompt shows what a function does or what a module contains.

## Common mistakes

**Forgetting the module name.** After `import math`, plain `sqrt(9)` raises a NameError. Write `math.sqrt(9)`, or use `from math import sqrt`.

**Calling a value or forgetting to call a function.** `math.pi()` fails because pi is a number. `math.sqrt` without brackets is the function itself, not a result.

**Expecting `round` to round halves up.** Python rounds halves to the nearest even number. Use `math.floor(x + 0.5)` if you need school rounding for positive numbers.

**Naming your own file `math.py`.** Then `import math` loads your file instead of the real module. Avoid module names for your files.

## Key points

- Call a function with brackets: `name(argument, ...)`; many functions return a value you can store or print.
- Built-ins are always there; other tools come from modules loaded with `import`.
- `import math` gives `math.sqrt`; `from math import sqrt` gives `sqrt`.
- `math.floor` and `math.ceil` round down and up; `round` rounds to the nearest, halves to even.
