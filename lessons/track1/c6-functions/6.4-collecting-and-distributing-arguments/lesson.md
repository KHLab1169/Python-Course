# Collecting and distributing arguments

*args and **kwargs to accept any number of arguments, and * and ** to spread a list or dictionary into a call.

## Idea

Some functions do not know how many arguments they will get. `print` takes any number of values; `max` takes two or two hundred. You can write functions like that with a star: a parameter written `*args` **collects** all extra positional arguments into a tuple, and `**kwargs` collects all extra keyword arguments into a dictionary. The names `args` and `kwargs` are only a convention; the stars do the work.

The stars also work the other way round, in a **call**. `f(*numbers)` **spreads** a list or tuple into separate positional arguments, and `f(**options)` spreads a dictionary into keyword arguments. That lets you keep arguments in a data structure and pass them all at once.

Together they are how flexible APIs and **wrapper** functions are built: a function can accept whatever it is given and pass it straight on to another function with `inner(*args, **kwargs)`, without knowing what the arguments are. You will see this again with decorators.

## How

- `def f(*args)`: extra positional arguments arrive as a tuple (empty if none).
- `def f(**kwargs)`: extra keyword arguments arrive as a dictionary.
- Order in a definition: normal parameters, `*args`, keyword-only parameters, `**kwargs`.
- `f(*seq)` spreads a sequence into positional arguments; `f(**d)` spreads a dictionary into keyword arguments.
- `inner(*args, **kwargs)` passes everything along unchanged.

## Common mistakes

**Forgetting the star in the call.** `volume(box)` passes one list and raises a TypeError. Write `volume(*box)`.

**Treating `args` as a list.** It is a tuple, so `args.append` fails. Convert with `list(args)` if you need to change it.

**Spreading a dictionary with keys that do not match.** `f(**{"size": 3})` raises a TypeError if `f` has no `size` parameter (and no `**kwargs`).

**Using `*args` when the count is fixed.** If a function always needs two values, name them. Stars are for genuinely variable inputs.

## Key points

- `*args` collects extra positional arguments into a tuple; `**kwargs` collects keyword ones into a dictionary.
- In a call, `*seq` and `**d` spread values out into separate arguments.
- `func(*args, **kwargs)` forwards any arguments unchanged.
- Name fixed parameters explicitly; use stars only for variable inputs.
