# --- greetings.py ---
"""Functions for greeting people."""

__all__ = ["greet"]              # only greet is exported by "import *"


def greet(name):
    return f"Hello, {name}!"


def farewell(name):
    return f"Goodbye, {name}."

# --- star_test.py ---
from greetings import *

print(greet("Ada"))
print("greet arrived:", "greet" in dir())
print("farewell arrived:", "farewell" in dir())

# farewell is still there; you just have to ask for it by name
import greetings
print(greetings.farewell("Ada"))