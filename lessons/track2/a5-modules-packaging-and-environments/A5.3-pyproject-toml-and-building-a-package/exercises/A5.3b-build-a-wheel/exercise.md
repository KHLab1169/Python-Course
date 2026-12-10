# Build a wheel

Build a wheel and an sdist, install the wheel in a fresh venv and run it.

## Hints

- pip install build, then python -m build creates both files in dist/.
- A wheel is a zip. unzip -l dist/*.whl shows exactly what gets installed.
- Create a brand-new venv outside the project folder, install the .whl file into it, and run the command from there.

## Explanation

Installing the wheel somewhere else, from another directory, proves the package works without your source tree on the path. py3-none-any in the name means pure Python, any OS. If the command fails with ModuleNotFoundError, a file was left out of the package, which unzip -l would have shown. Keep .venv/ in .gitignore: hatchling uses it to decide what goes into the sdist.

## Checklist

- Build a wheel and an sdist, install the wheel in a fresh venv and run it
