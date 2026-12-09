# Recap: Packaging your programs

## Summary

- A package needs a pyproject.toml that names it and says how to build it.
- The src layout keeps your package code in src/<name>/.
- Install your own package into a virtual environment with pip install -e . while you work on it.
- [project.scripts] turns a function into a command people can type in a terminal.
- python -m build makes a wheel and a source archive that anyone can pip install; twine uploads them to PyPI.
- PyInstaller bundles a program and Python itself into one file for people who do not have Python.

## Functions

| Call | What it does |
| --- | --- |
| python -m venv .venv | Creates a virtual environment in the .venv folder. |
| source .venv/bin/activate | Activates it (on Windows: .venv\Scripts\activate). |
| pyproject.toml [build-system] | Says which tool builds the package (here setuptools). |
| pyproject.toml [project] | The package's name, version, description and Python version. |
| pyproject.toml [project.scripts] | Maps a command name to module:function. |
| pip install -e . | Installs the package in the current folder in editable mode. |
| python -m build | Builds a wheel (.whl) and a source archive (.tar.gz) in dist/. |
| pip install dist/name.whl | Installs a built wheel. |
| twine upload --repository testpypi dist/* | Uploads your package to TestPyPI. |
| pyinstaller --onefile script.py | Builds a standalone executable in dist/. |

## Next

Chapter 19 closes the concepts part with habits of experienced programmers: prototyping, configuration files and logging.
