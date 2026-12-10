"""utilz: small, reusable helpers.

Run the examples with:  python -m doctest -v utilz.py
"""
import functools
import logging
import os
import time
from collections.abc import Iterable, Iterator
from contextlib import contextmanager

log = logging.getLogger("utilz")


def timed(func):
    """Log how long each call to func takes, keeping its name and docstring.

    >>> @timed
    ... def add(a, b):
    ...     "Add two numbers."
    ...     return a + b
    >>> add(2, 3)
    5
    >>> add.__name__, add.__doc__
    ('add', 'Add two numbers.')
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            log.info("%s took %.2f ms", func.__name__, (time.perf_counter() - start) * 1000)
    return wrapper


def retry(times=3, delay=0.1, exceptions=(Exception,)):
    """Retry on the given exceptions, re-raising after the last attempt.

    >>> calls = []
    >>> @retry(times=3, delay=0, exceptions=(ValueError,))
    ... def flaky():
    ...     calls.append(1)
    ...     if len(calls) < 3:
    ...         raise ValueError("not yet")
    ...     return "ok"
    >>> flaky(), len(calls)
    ('ok', 3)
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


class Timer:
    """Measure elapsed seconds.

    >>> with Timer() as t:
    ...     _ = sum(range(1000))
    >>> t.elapsed > 0
    True
    """
    def __enter__(self):
        self.start = time.perf_counter()
        self.elapsed = 0.0
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False


@contextmanager
def working_dir(path):
    """Change directory inside the block and always change back.

    >>> import tempfile
    >>> before = os.getcwd()
    >>> with working_dir(tempfile.gettempdir()):
    ...     os.getcwd() != before
    True
    >>> os.getcwd() == before
    True
    """
    old = os.getcwd()
    os.chdir(path)
    try:
        yield path
    finally:
        os.chdir(old)


def chunked(items: Iterable, size: int) -> Iterator[list]:
    """Yield lists of up to `size` items.

    >>> list(chunked("abcde", 2))
    [['a', 'b'], ['c', 'd'], ['e']]
    >>> list(chunked([], 3))
    []
    >>> next(chunked([1], 0))
    Traceback (most recent call last):
        ...
    ValueError: size must be at least 1
    """
    if size < 1:
        raise ValueError("size must be at least 1")
    chunk = []
    for item in items:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk
