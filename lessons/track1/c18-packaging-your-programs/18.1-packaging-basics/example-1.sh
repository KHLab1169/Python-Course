$ tree teatime
teatime
├── pyproject.toml
├── README.md
├── src
│   └── teatime
│       ├── __init__.py
│       └── cli.py
└── tests
    └── test_cli.py
$ cat teatime/pyproject.toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "teatime"
version = "0.1.0"
description = "Tells you how long to brew your tea"
requires-python = ">=3.10"
dependencies = []

[project.optional-dependencies]
dev = ["pytest"]

[project.scripts]
teatime = "teatime.cli:main"