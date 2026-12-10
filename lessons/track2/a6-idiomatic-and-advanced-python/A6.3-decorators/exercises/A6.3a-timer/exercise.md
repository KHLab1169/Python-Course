# Timer

A @timed decorator that logs duration and keeps __name__ and the docstring.

## Hints

- The wrapper records time.perf_counter() before and after calling the original function.
- Use try/finally so the time is logged even when the function raises.
- Put @functools.wraps(func) on the wrapper so __name__ and __doc__ survive.

## Explanation

The wrapper accepts any arguments with *args and **kwargs and passes them through untouched. finally guarantees the log line even on exceptions. Without functools.wraps the decorated function would be called 'wrapper' in tracebacks and help().
