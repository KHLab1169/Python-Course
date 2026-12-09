$ cat shop.py
import os, sys
import json

def total(prices, discount=[]):
    sum = 0
    for p in prices:
        sum += p
    if discount == None:
        return sum
    return sum - len(discount)

print(totl([1, 2]))
$ ruff check --select E,F,B --output-format concise shop.py
shop.py:1:1: E401 [*] Multiple imports on one line
shop.py:1:8: F401 [*] `os` imported but unused
shop.py:1:12: F401 [*] `sys` imported but unused
shop.py:2:8: F401 [*] `json` imported but unused
shop.py:4:28: B006 Do not use mutable data structures for argument defaults
shop.py:8:20: E711 Comparison to `None` should be `cond is None`
shop.py:12:7: F821 Undefined name `totl`
Found 7 errors.
[*] 4 fixable with the `--fix` option (2 hidden fixes can be enabled with the `--unsafe-fixes` option).