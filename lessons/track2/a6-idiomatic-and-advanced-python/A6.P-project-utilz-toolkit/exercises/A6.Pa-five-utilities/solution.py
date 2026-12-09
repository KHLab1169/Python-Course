"""utilz: small, reusable helpers."""
import functools
import logging
import os
import time
from collections.abc import Iterable, Iterator
from contextlib import contextmanager

log = logging.getLogger("utilz")


def timed(func):
    """Log how long each call to func takes."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            ms = (time.perf_counter() - start) * 1000
            log.info("%s took %.2f ms", func.__name__, ms)
    return wrapper


def retry(times=3, delay=0.1, exceptions=(Exception,)):
    """Call func again on the given exceptions, up to `times` attempts."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
                    log.warning("%s failed (attempt %d), retrying", func.__name__, attempt)
                    time.sleep(delay)
        return wrapper
    return decorator


class Timer:
    """Context manager that measures elapsed seconds in .elapsed."""
    def __enter__(self):
        self.start = time.perf_counter()
        self.elapsed = 0.0
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False


@contextmanager
def working_dir(path):
    """Change directory for the duration of the block, then restore it."""
    old = os.getcwd()
    os.chdir(path)
    try:
        yield path
    finally:
        os.chdir(old)


def chunked(items: Iterable, size: int) -> Iterator[list]:
    """Yield lists of up to `size` items."""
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


if __name__ == "__main__":
    assert list(chunked(range(5), 2)) == [[0, 1], [2, 3], [4]]
    with Timer() as t:
        sum(range(100_000))
    assert t.elapsed > 0
    print("utilz ok")
