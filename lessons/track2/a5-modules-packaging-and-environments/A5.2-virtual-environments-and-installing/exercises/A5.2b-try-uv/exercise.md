# Try uv

Repeat the exercise with uv and note the speed and commands side by side.

## Hints

- Install uv with pip install uv (or the official installer), then try uv venv and uv pip install.
- Prefix commands with time to measure them. Clear the cache first with uv cache clean for a fair cold run.
- For projects, uv init, uv add and uv run manage pyproject.toml and a uv.lock file for you.

## Explanation

uv resolves and installs in parallel and reuses a global cache, which is why it is often 10 to 100 times faster than pip. uv pip mirrors pip's commands so you can switch gradually. The project commands go further: uv.lock records exact versions for every platform, and uv sync makes .venv match it.

## Checklist

- Repeat the exercise with uv and note the speed and commands side by side
