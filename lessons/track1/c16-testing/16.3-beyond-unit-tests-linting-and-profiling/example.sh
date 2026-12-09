$ cat messy.py
import os, sys
def greet(name):
    message = "Hello " + name
    print("Hello", name)
greet("Ada")
$ ruff check --select E,F --output-format concise messy.py
messy.py:1:1: E401 [*] Multiple imports on one line
messy.py:1:8: F401 [*] `os` imported but unused
messy.py:1:12: F401 [*] `sys` imported but unused
messy.py:3:5: F841 Local variable `message` is assigned to but never used
Found 4 errors.
[*] 3 fixable with the `--fix` option (1 hidden fix can be enabled with the `--unsafe-fixes` option).
