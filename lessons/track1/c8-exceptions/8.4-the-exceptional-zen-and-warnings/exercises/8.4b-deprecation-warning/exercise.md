# Deprecation warning

Write old_function that issues a DeprecationWarning and then calls new_function. Show how to turn the warning into an error.

## Hints

- Import warnings. In old_function call warnings.warn("...", DeprecationWarning) and then return new_function(...).
- Pass stacklevel=2 so the warning points at the line that called old_function, not at old_function itself.
- warnings.simplefilter("error", DeprecationWarning) turns that kind of warning into an exception you can catch with try/except.

## Explanation

A deprecation warning tells people a function still works but will go away, giving them time to switch. Turning warnings into errors is useful in tests, so you notice deprecated calls before they break. stacklevel=2 makes the warning point at the caller's line instead of the line inside old_function. When the deprecated function lives in a module you import, it is also what lets Python's default filter show the warning at all.
