# Compose

Write compose(*funcs) and use it to build a text cleaning pipeline.

## Hints

- compose(f, g)(x) should mean f(g(x)), so the last function runs first.
- functools.reduce can fold a list of functions into one function.
- With no functions, return the identity, lambda x: x. Then build a cleaner from str.strip, str.lower and a function that collapses spaces.

## Explanation

reduce starts from the identity function and wraps one function around it at a time, giving a single callable. The order follows maths: the last argument is applied first, so str.lower runs before the others here. Mixing up the order is the usual bug; some people prefer a left-to-right pipe() for that reason.
