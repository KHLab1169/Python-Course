# Examples for A5.2

## Worked example: A virtual environment in five commands

Each project gets its own folder of packages, so upgrading a library for one project cannot break another. Never commit .venv; commit the list of requirements instead.

## Example 1: An environment with venv and pip

After activation, `python` points inside the project's `.venv`, and after `deactivate` it is the system Python again. Installing one package brought in four dependencies, and `pip freeze` pinned all five exactly, which is what makes `requirements.txt` reproducible. This session was recorded on a real machine.

## Example 2: The same job with uv

`uv add` created the environment, installed the packages, wrote the dependency into `pyproject.toml` and pinned everything in `uv.lock`, in one command. `uv run` used the environment without activating it. A teammate runs `uv sync` to get exactly the same versions.
