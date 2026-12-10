# Examples for A14.4

## Worked example: Reading pyproject.toml with tomllib

pyproject.toml is the one file every modern tool reads: pip, uv, Poetry, PDM and Hatch all take the [project] table (the standard from PEP 621), and [build-system] says which backend builds the wheel. tomllib (Python 3.11+) reads it; it is read-only, so tools that edit the file use tomli-w or tomlkit.

## Example 1: Normalising and comparing dependency names

The declared names are written three different ways, but after normalisation they match the lock file exactly. The package left over, sqlparse, is an indirect dependency pulled in by something else, which is precisely what a lock file is for: pinning the packages you never asked for by name.

## Example 2: The same project with uv and with pip

uv writes pyproject.toml (ranges), uv.lock (exact versions with hashes) and .python-version, and `uv run` makes sure the environment matches before running. The pip version works everywhere but mixes development and runtime packages in one frozen list; teams often split it into requirements.txt and requirements-dev.txt, or move to a tool with a lock file.
