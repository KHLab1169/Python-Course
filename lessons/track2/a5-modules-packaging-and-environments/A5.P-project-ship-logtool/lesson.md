# Project: ship logtool

Turn the log analyzer into something a stranger can install.

## Idea

The project turns the log analyzer from module 3 into **logtool**, something a stranger can install and use with one command. Packaging is where good code meets other people's machines, and the checklist is concrete.

**Structure**: a src layout package, `pyproject.toml` with complete metadata, a `[project.scripts]` entry point so `logtool` is a real command, and `__version__` kept in one place. **Documentation**: a README that answers in two minutes what it does, how to install it, and how to use it, with real example output; a CHANGELOG listing what changed in each version; a LICENSE. **Quality**: tests in `tests/`, a `.gitignore`, and a clean git history with a tag per release.

Then verify like a stranger would: build the wheel, install it into a **fresh** virtual environment, and run the command from a different folder. That catches the classic mistakes: a module missing from the wheel, a data file not included, an import that only worked because you ran from the project folder. Optionally publish to **TestPyPI** first to rehearse the release.

## How

- `src/logtool/{__init__.py, cli.py, parsing.py, report.py}`; `tests/`; `pyproject.toml`; README, CHANGELOG, LICENSE.
- `[project.scripts] logtool = "logtool.cli:main"`; `main(argv=None)` returns an exit code.
- `logtool --version` via `argparse`'s `action="version"` and `importlib.metadata.version("logtool")`.
- `uv build`, then install the wheel in a fresh venv and run it from another folder.
- Tag `v0.1.0`; write the CHANGELOG entry before tagging.

## Common mistakes

**Only testing from the project folder.** Imports may work by accident. Install the wheel in a fresh environment and run it elsewhere.

**Writing the version in several files.** They drift apart. Keep it in `pyproject.toml` and read it with `importlib.metadata`.

**A README with no install steps or example output.** Nobody will try it.

## Key points

- Src layout, complete `pyproject.toml`, an entry point, tests and docs.
- Read the version from installed metadata.
- Verify like a stranger: fresh environment, built wheel, another folder.
- README with install, usage and real output; CHANGELOG and licence; tag releases.
