# Examples for A5.3

## Worked example: A minimal pyproject.toml

One file replaces setup.py, setup.cfg and requirements for libraries. With the src layout (src/greeter/...), tests run against the installed package rather than the source folder by accident.

## Example 1: A complete pyproject.toml for a CLI package

The build system and the project metadata are separate tables. Optional dependency groups such as `dev` install with `pip install -e ".[dev]"`. The scripts entry connects a command name to a function, and tools like Ruff read their own `[tool.*]` sections from the same file.

## Example 2: Build a wheel, install it, run the command

The wheel contains the package plus a `dist-info` folder with metadata and the entry point. Installing it into a fresh environment created a real `tipsplit` command. Testing the built wheel in a clean environment catches missing files that an editable install would hide. Recorded on a real machine.
