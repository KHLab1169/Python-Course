# Build a wheel

Build your package and install the wheel in a fresh virtual environment.

## Hints

- Install the build tool with pip install build, then run python -m build in the folder that holds pyproject.toml.
- Look in the dist folder: the file ending in .whl is the wheel.
- Make a new virtual environment in another folder, activate it, and pip install the path to the .whl file. Then run your greet command.

## Explanation

The wheel is a ready-to-install zip of your package, so installing it needs no source code and no build step. Testing in a fresh environment proves the package works on its own and does not depend on files that only exist in your project folder. If you change the code, raise the version number before building again, or pip may think nothing changed.

## Checklist

- Build your package and install the wheel in a fresh virtual environment
