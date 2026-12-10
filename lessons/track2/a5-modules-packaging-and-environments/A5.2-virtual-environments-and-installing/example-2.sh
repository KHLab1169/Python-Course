$ uv init --app tipcalc
Initialized project `tipcalc` at `~/tipcalc`
$ cd tipcalc
$ uv add requests
Using CPython 3.12.3 interpreter at: /usr/bin/python3.12
Creating virtual environment at: .venv
Resolved 6 packages in 272ms
Installed 5 packages in 5ms
 + certifi==2026.10.23
 + charset-normalizer==3.5.2
 + idna==3.20
 + requests==2.34.2
 + urllib3==2.8.0
$ cat pyproject.toml
[project]
name = "tipcalc"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.34.2",
]
$ uv run python -c 'import requests; print(requests.__version__)'
2.34.2
$ ls
README.md  main.py  pyproject.toml  uv.lock