import doctest
from collections import deque
from itertools import islice

def chunked(iterable, size):
    """Yield lists of up to ``size`` items.

    >>> list(chunked("abcdefg", 3))
    [['a', 'b', 'c'], ['d', 'e', 'f'], ['g']]
    >>> list(chunked([], 2))
    []
    >>> list(chunked("ab", 0))
    Traceback (most recent call last):
    ValueError: size must be at least 1, got 0
    """
    if size < 1:
        raise ValueError(f"size must be at least 1, got {size}")
    it = iter(iterable)
    while batch := list(islice(it, size)):
        yield batch

def window(iterable, n):
    """Yield sliding windows of ``n`` consecutive items as tuples.

    >>> list(window([1, 2, 3, 4], 2))
    [(1, 2), (2, 3), (3, 4)]
    """
    it = iter(iterable)
    buf = deque(islice(it, n - 1), maxlen=n)
    for item in it:
        buf.append(item)
        yield tuple(buf)

def first(iterable, default=None):
    """Return the first item, or ``default`` if there is none.

    >>> first(x for x in range(10) if x > 6)
    7
    >>> first([], default="empty")
    'empty'
    """
    return next(iter(iterable), default)

print(doctest.testmod())