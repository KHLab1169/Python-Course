# Examples for A5.P

## Worked example: The shape of an installable CLI project

Keep the command-line layer thin: it parses arguments and prints, and everything else lives in plain functions that tests can call directly.

## Example 1: A version flag read from the installed metadata

`importlib.metadata` reads the version from the installed package's metadata, so `pyproject.toml` stays the single place where the version is written. When the package is not installed, the fallback keeps the tool working. `action="version"` prints and exits with code 0.

## Example 2: What a README should cover

In two minutes a stranger learns what the tool does, how to install it, what the output looks like and how to contribute. Real example output is the most persuasive part. `pipx` and `uv tool` install command-line tools in their own isolated environments.
