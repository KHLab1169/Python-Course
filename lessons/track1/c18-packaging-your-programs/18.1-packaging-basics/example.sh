$ cat pyproject.toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "teatime"
version = "0.1.0"
description = "Tells you how long to brew your tea"
requires-python = ">=3.10"

$ cat src/teatime/__init__.py
TIMES = {"green": 2, "black": 4, "herbal": 6}

def brew(kind):
    return f"Brew {kind} tea for {TIMES[kind]} minutes."

$ python -m venv .venv
$ source .venv/bin/activate          # on Windows: .venv\Scripts\activate
(.venv) $ pip install -q -e .
(.venv) $ cd ~
(.venv) $ python -c "import teatime; print(teatime.brew('green'))"
Brew green tea for 2 minutes.
