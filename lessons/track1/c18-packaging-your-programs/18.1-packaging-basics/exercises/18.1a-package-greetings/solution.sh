# Folder layout:
#   greetings-project/
#   ├── pyproject.toml
#   └── src/
#       └── greetings/
#           └── __init__.py

# --- pyproject.toml ---
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "greetings"
version = "0.1.0"
description = "Friendly greetings"
requires-python = ">=3.10"

# --- src/greetings/__init__.py ---
"""Friendly greetings."""

def greet(name, greeting="Hello"):
    """Return a greeting for name."""
    return f"{greeting}, {name}!"

# --- terminal ---
$ cd greetings-project
$ python -m venv .venv
$ source .venv/bin/activate        # Windows: .venv\Scripts\activate
(.venv) $ pip install -e .
(.venv) $ pip list | grep -i greetings
greetings 0.1.0 /home/you/greetings-project
(.venv) $ cd ~                      # anywhere outside the project
(.venv) $ python -c "from greetings import greet; print(greet('Ada'))"
Hello, Ada!
