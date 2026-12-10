# Travel up

Write three functions that call each other where the innermost one raises. Catch the error in the outermost and print the traceback with the traceback module.

## Hints

- Write inner() so it raises, for example by dividing by zero. middle() calls inner(); outer() calls middle().
- Only outer() needs a try/except. The exception travels up through middle() on its own.
- In the except block, import traceback and call traceback.print_exc() to print the full path the exception took.

## Explanation

When inner raises, Python looks for a matching except in inner, then middle, then outer, unwinding the calls one by one until something handles it. The traceback lists every call on that path, newest last. A common mistake is catching errors too early, deep inside helper functions, where you do not yet know what the right response is.
