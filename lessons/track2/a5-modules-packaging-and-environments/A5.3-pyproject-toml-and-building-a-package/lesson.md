# pyproject.toml and building a package

Project metadata, entry points, build backends, editable installs and wheels.

## Idea

`pyproject.toml` is the single configuration file for a modern Python project. Its `[project]` table holds the **metadata**: name, version, description, required Python version, dependencies and optional extras. Its `[build-system]` table names the **build backend** (hatchling, setuptools, flit, uv_build...) that turns your source into installable files. Other tools (Ruff, pytest, mypy) keep their settings in `[tool.*]` tables of the same file.

Building produces two kinds of **distribution**. An **sdist** (`.tar.gz`) is the source plus metadata. A **wheel** (`.whl`) is a ready-to-install zip: installing it just copies files, which is fast and needs no build tools. `uv build` or `python -m build` creates both in `dist/`.

**Entry points** turn functions into commands. `[project.scripts]` with `tipsplit = "tipsplit.cli:main"` tells the installer to create a `tipsplit` executable that calls `main()`, on every operating system. The recommended **src layout** puts the package in `src/tipsplit/`, so tests cannot accidentally import the source folder instead of the installed package. During development, an **editable install** (`pip install -e .` or `uv sync`) links the environment to your source, so edits take effect without reinstalling.

## How

- `[build-system]`: `requires = ["hatchling"]`, `build-backend = "hatchling.build"`.
- `[project]`: `name`, `version`, `description`, `readme`, `requires-python`, `dependencies`, `[project.optional-dependencies]`.
- `[project.scripts]` `cmd = "package.module:function"`.
- Layout: `src/package/__init__.py`, `tests/`, `pyproject.toml`, `README.md`.
- `uv build` (or `python -m build`) → `dist/*.whl` and `dist/*.tar.gz`.
- `pip install -e .` for development; `pip install dist/x.whl` to test the real artefact.

## Common mistakes

**Testing only with an editable install.** Files left out of the wheel go unnoticed. Install the built wheel in a fresh environment before releasing.

**A flat layout where tests import the source folder.** Use the src layout.

**Forgetting to bump `version`.** Package indexes refuse to replace an existing version.

## Key points

- `pyproject.toml` holds metadata, build backend and tool settings.
- Wheels install by copying files; sdists carry the source.
- `[project.scripts]` creates cross-platform commands.
- Use the src layout and editable installs while developing; test the real wheel before release.
