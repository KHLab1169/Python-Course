# Formatting and linting with Ruff

ruff check, ruff format, configuring rules in pyproject.toml and pre-commit hooks.

## Idea

Two kinds of tool keep code consistent automatically. A **formatter** rewrites code into one standard layout (spacing, line breaks, quotes) so nobody spends review time on style. A **linter** reads code and reports likely bugs and bad patterns: unused imports, undefined names, bare `except`, mutable default arguments, outdated syntax. **Ruff** does both, extremely quickly: `ruff check` lints, `ruff format` formats in a style compatible with Black.

Ruff's rules are grouped by letter codes taken from the tools it replaces: `E`/`W` (pycodestyle style), `F` (pyflakes: real errors like unused or undefined names), `I` (import sorting), `UP` (pyupgrade: modern syntax), `B` (bugbear: likely bugs), `SIM` (simplifications). Choose the groups in `[tool.ruff.lint]` of `pyproject.toml`. Many problems are fixed automatically with `--fix`; the rest need a human.

To make the checks unavoidable, run them on every commit with **pre-commit**, a tool that runs configured hooks when you `git commit`, and again in CI. Then style is never discussed in reviews and many bugs never reach the repository.

## How

- `ruff check .` lints; `ruff check --fix .` repairs what it safely can; `ruff format .` formats.
- `[tool.ruff]` `line-length`, `target-version`; `[tool.ruff.lint]` `select = ["E", "F", "I", "UP", "B", "SIM"]`.
- Ignore a rule on one line with `# noqa: E501`; per-file ignores in config for tests.
- pre-commit: a `.pre-commit-config.yaml` listing the ruff hooks, then `pre-commit install`.
- Run the same commands in CI so nothing unformatted is merged.

## Common mistakes

**Arguing about style in reviews.** Let the formatter decide.

**Blanket `# noqa` comments.** They hide real problems. Name the rule, and use them sparingly.

**Running checks only on your own machine.** Add them to pre-commit and CI.

## Key points

- A formatter fixes layout; a linter finds likely bugs.
- Ruff does both; choose rule groups in `pyproject.toml`.
- `--fix` repairs the mechanical problems; design problems need you.
- pre-commit and CI make the checks automatic.
