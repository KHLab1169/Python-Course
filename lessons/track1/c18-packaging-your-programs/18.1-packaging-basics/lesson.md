# Packaging basics

Project layout, pyproject.toml, installing your own package in a virtual environment, and console scripts.

## Idea

**Packaging** turns a folder of Python files into something others (or you, on another computer) can install with one `pip install` command. An installed package can be imported from anywhere and can provide command-line programs, and its dependencies are installed along with it.

A modern project has a standard layout: a `pyproject.toml` file describing the project, a `src/` folder containing the package (a folder with an `__init__.py`), a `tests/` folder and a README. `pyproject.toml` holds the name, version, description, required Python version, dependencies and **entry points**: `[project.scripts]` maps a command name to a function, and pip creates that command when it installs the package.

Install and develop inside a **virtual environment**, a private folder of packages for one project. `python -m venv .venv` creates it; activating it makes `python` and `pip` use it. Then `pip install -e .` installs your own project in **editable** mode, so changes to the source take effect immediately without reinstalling. Each project gets its own environment, so their dependencies never clash.

## How

- Layout: `pyproject.toml`, `README.md`, `src/yourpkg/__init__.py`, `src/yourpkg/cli.py`, `tests/`.
- `[build-system]` names the build tool (setuptools, hatchling...); `[project]` holds name, version, dependencies.
- `[project.scripts]` `name = "yourpkg.cli:main"` creates a command that calls `main()`.
- `python -m venv .venv`, then activate (`source .venv/bin/activate`, or `.venv\Scripts\activate` on Windows).
- `pip install -e .` installs your project in editable mode; `pip install -e ".[dev]"` adds optional extras.
- Add `.venv/` to `.gitignore`; it should never be committed.

## Common mistakes

**Installing packages globally for every project.** Versions clash between projects. Use one virtual environment per project.

**Committing the `.venv` folder.** It is large and specific to one computer. Add it to `.gitignore`; others recreate it from `pyproject.toml`.

**Forgetting `-e` while developing.** Without it you must reinstall after every change.

**An entry point that does not match the code.** `teatime.cli:main` must be a real module and function, or the command fails when run.

## Key points

- `pyproject.toml` describes the project, its dependencies and its commands.
- Use the `src/` layout with a package folder and a `tests/` folder.
- One virtual environment per project; `pip install -e .` for editable installs.
- `[project.scripts]` turns a function into an installable command.
