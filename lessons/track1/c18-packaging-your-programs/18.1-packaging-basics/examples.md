# Examples for 18.1

## Worked example: A package you can install

The code lives in src/teatime/, and pyproject.toml says what the package is called and how to build it. pip install -e . installs it in 'editable' mode: Python finds the package from any folder, and changes you make to the code take effect without reinstalling.

## Example 1: Project layout and pyproject.toml

`src/teatime` is the importable package. `[project.scripts]` says: create a command called `teatime` that runs the `main` function in `teatime/cli.py`. The `dev` extra lists tools needed only while developing.

## Example 2: The code behind the command

This would live in `src/teatime/cli.py`. `main` takes an optional argument list, so tests can call it directly; when pip's generated `teatime` command runs it, `argv` is `None` and the real command line is used. Returning 0 or 1 becomes the program's exit status.
