# Scope

Local and global names, the global statement and why to avoid it, nested functions and closures.

## Idea

Every name lives in a **scope**, the region of the program where it can be seen. Names assigned inside a function are **local**: they are created when the function runs and disappear when it returns. Names assigned at the top level of a file are **global**: every function in the file can read them. When Python looks up a name, it searches the local scope first, then any enclosing functions, then the global scope, then the built-ins (the **LEGB** rule).

Reading a global from inside a function is fine. **Assigning** to it is different: any name assigned anywhere in a function is treated as local for the whole function. So `count = count + 1` inside a function raises an UnboundLocalError, because Python has already decided `count` is local and it has no value yet. The `global` statement overrides that, but functions that change globals are hard to test and reason about. Pass values in and return results out instead.

A function defined inside another can read the outer function's names, even after the outer function has returned. Such an inner function is a **closure**: it carries its surrounding names with it. Closures are a neat way to make small configurable functions, and `nonlocal` lets the inner function change an outer name.

## How

- Local names: assigned inside the function, gone when it returns.
- Global names: assigned at the top level of the file; readable from any function.
- Lookup order: Local, Enclosing function, Global, Built-in.
- Assigning to a name inside a function makes it local everywhere in that function.
- `global name` lets a function assign a global (avoid it); `nonlocal name` lets a nested function assign an enclosing function's name.
- A closure is an inner function that remembers the names of the function that created it.

## Common mistakes

**Assigning to a global inside a function.** It raises an UnboundLocalError (or silently creates a local). Return the new value instead of using `global`.

**Expecting a local name to exist after the function returns.** Locals vanish; return what the caller needs.

**Shadowing built-ins.** Naming a variable `list`, `sum` or `max` hides the built-in in that scope, and later calls to it fail.

**Closures in a loop.** `[lambda: i for i in range(3)]` all see the last `i`. Pass it as a default: `lambda i=i: i`.

## Key points

- Names assigned in a function are local; top-level names are global.
- Python looks names up in Local, Enclosing, Global, then Built-in scope.
- Assigning a name anywhere in a function makes it local there; prefer return values over `global`.
- Closures remember their enclosing names; `nonlocal` lets them change those names.
