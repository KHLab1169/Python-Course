# Console script

Package your argparse tool so that running mytool --help works after pip install -e .

## Hints

- Use the src layout: src/mytool/__init__.py and src/mytool/cli.py, with pyproject.toml at the top.
- The [project.scripts] table maps a command name to package.module:function.
- pip install -e . installs in editable mode: code changes apply without reinstalling. Then mytool --help runs your main().

## Explanation

pip reads [project.scripts] and writes a small mytool launcher into the environment's bin folder that calls mytool.cli:main. main returns an exit code, and sys.exit passes it to the shell. If the command is not found, the venv is usually not activated or the package was installed into a different Python.

## Checklist

- Package your argparse tool so that running mytool --help works after pip install -e
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
