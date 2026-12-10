# The packaging tool landscape

What pip, venv, uv, Poetry, PDM, Pipenv, conda and pyenv each solve, how pyproject.toml and lock files fit together, and how to read a project's dependencies with tomllib.

## Idea

Every Python team uses some combination of the same building blocks: an **interpreter** (installed by the system, python.org, `pyenv`, `uv` or conda), a **virtual environment** per project so dependencies do not collide, an **installer** that downloads packages from PyPI, and a record of what the project needs. The tools differ mostly in how many of these jobs they combine. `pip` installs into whatever environment is active and `venv` creates environments; together with a `requirements.txt` they are the baseline every other tool is compared with.

**pyproject.toml** is the standard project file. Its `[project]` table (PEP 621) holds the name, version, supported Python versions and dependency ranges such as `requests>=2.31`; `[build-system]` names the backend (hatchling, setuptools, flit, pdm-backend, poetry-core) that builds the wheel. A **lock file** records the exact version of every package, including indirect ones, so every machine and CI run installs the same thing. **uv** (fast, written in Rust) combines pip, venv, pyenv and a lock file (`uv.lock`) in one tool; **Poetry** and **PDM** also manage the environment and lock (`poetry.lock`, `pdm.lock`); **Pipenv** uses its own Pipfile and Pipfile.lock; **conda** manages non-Python libraries too (compilers, CUDA, GDAL), which is why data science teams use it.

You do not need to master them all, but on a new team you should be able to recognise the files and run the project: `uv.lock` means `uv sync`, `poetry.lock` means `poetry install`, `Pipfile` means `pipenv install`, `environment.yml` means `conda env create`, and a plain `requirements.txt` means `python -m venv .venv` then `pip install -r requirements.txt`. Dependency names are compared after **normalisation** (PEP 503: lower case, runs of `-`, `_` and `.` become `-`), so `Django_REST.framework` and `django-rest-framework` are the same project.

## How

- Look for the lock file to know the tool: uv.lock, poetry.lock, pdm.lock, Pipfile.lock, environment.yml, requirements.txt.
- Declare dependencies as ranges in pyproject.toml; let the lock file pin exact versions.
- One virtual environment per project; never install project packages into the system Python.
- Commit the lock file for applications; libraries publish ranges and are tested against the latest versions.
- `uv python install 3.12` or `pyenv install 3.12` to get a specific interpreter.

## Common mistakes

**Installing into the system Python.** Packages collide between projects; always use a virtual environment.

**Committing `.venv/` instead of the lock file.** Environments are machine-specific; the lock file is what reproduces them.

**Pinning exact versions in a library's pyproject.toml.** It makes your library impossible to install next to others; use ranges.

**Comparing package names as plain strings.** Normalise them first (PEP 503).

## Key points

- pyproject.toml declares the project; a lock file pins every exact version.
- uv, Poetry, PDM and Pipenv combine environments, installing and locking; conda also handles non-Python libraries.
- Recognise the files and you can run any project on day one.
- Normalise package names before comparing them.
