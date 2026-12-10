$ cat messy.py
import os, sys
from typing import List, Optional
import json

def load(path: str, cache: dict = {}) -> Optional[List[str]]:
    if path in cache: return cache[path]
    try:
        data = json.load(open(path))
    except:
        return None
    result = [ str(x) for x in data ]
    cache[path]=result
    return result
$ ruff check messy.py
messy.py:1:1: E401 [*] Multiple imports on one line
messy.py:1:1: I001 [*] Import block is un-sorted or un-formatted
messy.py:1:8: F401 [*] `os` imported but unused
messy.py:1:12: F401 [*] `sys` imported but unused
messy.py:2:1: UP035 `typing.List` is deprecated, use `list` instead
messy.py:5:35: B006 Do not use mutable data structures for argument defaults
messy.py:5:42: UP045 [*] Use `X | None` for type annotations
messy.py:5:51: UP006 [*] Use `list` instead of `List` for type annotation
messy.py:6:21: E701 Multiple statements on one line (colon)
messy.py:8:26: SIM115 Use a context manager for opening files
messy.py:9:5: E722 Do not use bare `except`
Found 11 errors.
[*] 6 fixable with the `--fix` option.
$ ruff check --fix messy.py
messy.py:4:35: B006 Do not use mutable data structures for argument defaults
messy.py:5:21: E701 Multiple statements on one line (colon)
messy.py:7:26: SIM115 Use a context manager for opening files
messy.py:8:5: E722 Do not use bare `except`
Found 12 errors (8 fixed, 4 remaining).
$ ruff format messy.py
1 file reformatted
$ cat messy.py
import json


def load(path: str, cache: dict = {}) -> list[str] | None:
    if path in cache:
        return cache[path]
    try:
        data = json.load(open(path))
    except:
        return None
    result = [str(x) for x in data]
    cache[path] = result
    return result