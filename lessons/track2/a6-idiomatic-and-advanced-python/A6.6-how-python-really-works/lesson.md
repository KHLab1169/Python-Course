# How Python really works

Names and objects, mutability, identity vs equality, closures, copy vs deepcopy, reference counting and the GIL.

## Idea

Python variables are **names bound to objects**. Assignment never copies: `b = a` makes a second name for the same object. Every object has an **identity** (`id(obj)`, compared with `is`), a **type**, and a **value** (compared with `==`). `is` asks "same object?", `==` asks "equal value?". Use `is` only for singletons like `None`, because small-integer and string caching make `is` on other values unpredictable.

**Mutability** decides what happens when two names share an object. Changing a mutable object (list, dict, set) in place is visible through every name; "changing" an immutable one (int, str, tuple) actually creates a new object and rebinds only the name used. Function arguments follow the same rule ("pass by object reference"): a function can mutate a list you pass in, but reassigning its parameter does not affect your variable. `copy.copy` duplicates the outer object; `copy.deepcopy` duplicates everything inside it too.

CPython frees memory with **reference counting**: each object counts the names and containers pointing at it, and is destroyed when the count reaches zero (a cycle collector handles reference loops). The **GIL** (global interpreter lock) lets only one thread run Python bytecode at a time in standard CPython, simplifying memory management; it is why threads help with waiting (I/O) but not with pure-Python number crunching, which needs processes (module 9). Python 3.13 added an experimental free-threaded build without the GIL.

## How

- `==` value equality; `is` identity; `is None` for None checks.
- Mutating (`append`, `d[k] = v`) affects every name; rebinding (`x = ...`, `x += 1` on immutables) affects one.
- Functions receive references: mutation is visible to the caller, rebinding is not.
- `copy.copy` shallow, `copy.deepcopy` deep.
- `sys.getrefcount(obj)` shows references (plus one for the call itself).
- Threads for I/O-bound work; processes for CPU-bound Python because of the GIL.

## Common mistakes

**`if x is 0` or `is "text"`.** It depends on caching. Use `==`; keep `is` for None.

**Expecting a function to leave your list alone.** It can mutate it. Pass a copy if that matters.

**Using threads to speed up CPU-bound Python.** The GIL prevents it on standard CPython. Use processes.

## Key points

- Names point at objects; assignment never copies.
- `is` checks identity, `==` checks value.
- Mutation is shared by every name; rebinding changes one name.
- Reference counting frees memory; the GIL limits threads to one running Python bytecode at a time.
