# Virtual environments and installing

venv, pip, requirements files, lock files and what uv changes.

## Idea

Different projects need different versions of the same libraries, and installing everything into the system Python soon breaks something. A **virtual environment** is a folder containing its own Python executable link and its own `site-packages`, so each project has an isolated set of packages. `python -m venv .venv` creates one; **activating** it puts its `bin` (or `Scripts` on Windows) first on your PATH, so `python` and `pip` refer to the environment's copies.

`pip install requests` installs a package and its dependencies from PyPI. To let someone else reproduce your setup, record what you use. A **requirements file** lists packages, ideally with exact versions (`pip freeze > requirements.txt`), and `pip install -r requirements.txt` recreates it. Exact pins of every transitive dependency are a **lock file**; they make installs reproducible across machines and over time.

**uv** is a fast, modern tool that combines these jobs. `uv init` creates a project with a `pyproject.toml`, `uv add requests` records the dependency and installs it into an automatically created `.venv`, `uv.lock` pins every package exactly, and `uv run` runs commands inside the environment without activating anything. The ideas are the same as venv and pip; uv just makes the reproducible way the default.

## How

- `python -m venv .venv`; activate with `source .venv/bin/activate` (macOS/Linux) or `.venv\Scripts\activate` (Windows); `deactivate` to leave.
- Always `python -m pip install ...` so pip matches the interpreter.
- `pip freeze > requirements.txt`; `pip install -r requirements.txt`.
- uv: `uv init`, `uv add pkg`, `uv remove pkg`, `uv run cmd`, `uv sync` (recreate from the lock file).
- Commit `pyproject.toml` and the lock file; never commit `.venv`.

## Common mistakes

**Installing packages into the system Python.** Projects then conflict. Use a virtual environment per project.

**Committing `.venv` to git.** It is large and machine-specific. Commit the requirements or lock file instead.

**Plain `pip` when several Pythons exist.** It may install elsewhere. Use `python -m pip`, or uv.

## Key points

- A virtual environment isolates each project's packages.
- Activate, install with `python -m pip`, freeze to a requirements file.
- Lock files pin every dependency for reproducible installs.
- uv combines environment, install, lock and run into a few fast commands.
