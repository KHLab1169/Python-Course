# 1. Install a linter (once):
$ pip install ruff

# 2. The program before linting:
$ cat temperature.py
# temperature.py (from chapter 1, as first written)
import math, sys
celsius = float(input("Temperature in Celsius: "))
fahrenheit = celsius * 9/5 + 32
if fahrenheit == None:
    print("Something went wrong")
print("That is", fahrenheit, "degrees Fahrenheit")

# 3. Run the linter (E = style errors, F = likely bugs):
$ ruff check --select E,F --output-format concise temperature.py
temperature.py:2:1: E401 [*] Multiple imports on one line
temperature.py:2:8: F401 [*] `math` imported but unused
temperature.py:2:14: F401 [*] `sys` imported but unused
temperature.py:5:18: E711 Comparison to `None` should be `cond is None`
Found 4 errors.
[*] 3 fixable with the `--fix` option (1 hidden fix can be enabled with the `--unsafe-fixes` option).

# 4. Fix each warning:
#    - remove the imports that are never used
#    - put each import on its own line (here they all went away)
#    - == None is never right; and fahrenheit can never be None here, so the whole if goes

# 5. The program after:
$ cat temperature.py
# temperature.py: converts Celsius to Fahrenheit.
celsius = float(input("Temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print("That is", fahrenheit, "degrees Fahrenheit")

$ ruff check --select E,F --output-format concise temperature.py
All checks passed!

# Prefer pylint? pip install pylint, then: pylint temperature.py  (it is stricter and also scores your code)
