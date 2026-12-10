import functools
import time

__all__ = ["retry", "pipe"]

def retry(times=3, delay=0.01, backoff=2.0, exceptions=(Exception,)):
    """Retry a function on the given exceptions, waiting longer after each failure."""
    if times < 1:
        raise ValueError("times must be at least 1")
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            wait = delay
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
                    wrapper.waits.append(round(wait, 3))
                    time.sleep(wait)
                    wait *= backoff
        wrapper.waits = []
        return wrapper
    return decorator

def pipe(*funcs):
    """Compose functions left to right: pipe(f, g)(x) == g(f(x))."""
    return lambda value: functools.reduce(lambda acc, f: f(acc), funcs, value)

attempts = iter([OSError, OSError, OSError, "data"])
@retry(times=4, exceptions=(OSError,))
def download():
    result = next(attempts)
    if result is OSError:
        raise OSError("network down")
    return result

print(download(), "after waiting", download.waits)
clean = pipe(str.strip, str.lower, lambda s: s.replace(" ", "-"))
print(clean("  Hello Python World "), "| public API:", __all__)