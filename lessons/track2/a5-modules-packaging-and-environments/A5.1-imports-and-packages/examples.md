# Examples for A5.1

## Worked example: What import actually does

A module's code runs once, on first import; later imports reuse the object cached in sys.modules. The directory of the script you run is put at the front of sys.path, which is why local files can shadow standard modules.

## Example 1: A package, its __init__, and the module cache

The package's `__init__.py` ran once, despite two imports, because the second came from the `sys.modules` cache. Inside the package, `circle.py` imported its sibling with a relative import, and `__init__.py` re-exported `area` under a friendlier name. The leading underscore marks `_units` as internal.

## Example 2: Why circular imports break, and the fix

`orders` started running, imported `customers`, which tried to import `Order` from the half-finished `orders` module, where `Order` did not exist yet. Moving the shared classes into a third module removed the cycle. Each test runs in a fresh Python process so the module cache starts empty.
