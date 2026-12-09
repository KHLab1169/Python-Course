# Static checking with mypy

Strict mode, reading errors, TypedDict, Literal and narrowing.

## Idea

**mypy** reads your annotated code without running it and reports places where types do not fit: calling a method on something that might be None, adding a number to a string, passing the wrong argument, returning the wrong type. These are exactly the bugs that slip past quick manual tests and appear in production on the one code path nobody tried.

By default mypy only checks functions that have annotations, so untyped code passes silently. **Strict mode** (`mypy --strict`, or `strict = true` in `pyproject.toml`) also requires every function to be annotated and turns on many extra checks. Start strict on new projects; on old ones, enable it module by module.

Reading the errors is a skill. Each line names the file, the line, the problem and an error code in brackets (`[index]`, `[arg-type]`, `[union-attr]`). The most common fix is **narrowing**: proving to the checker that a value is a particular type. After `if x is None: return`, mypy knows `x` is not None; `isinstance` checks narrow unions the same way. `Literal["asc", "desc"]` restricts a parameter to exact values, and `assert_never` in the last branch of a `match` makes mypy confirm every case is handled.

## How

- `pip install mypy` (or `uv add --dev mypy`); run `mypy src/` or `mypy --strict file.py`.
- Configure in `pyproject.toml`: `[tool.mypy]` with `strict = true`.
- Narrow with `if x is None:`, `isinstance(x, str)`, early returns, or `match`.
- `Literal[...]` for fixed string options; `TypedDict` for dict shapes.
- `assert_never(x)` in the final branch makes missing cases a type error.
- Silence one line only when you must: `# type: ignore[code]`, with the code.

## Common mistakes

**Running mypy without strict mode on new code.** Unannotated functions are skipped silently.

**`# type: ignore` without an error code.** It hides future errors on that line too. Add the code, or fix the cause.

**Casting to make errors go away.** `cast` tells mypy to trust you. Narrow with real checks instead.

## Key points

- mypy finds type bugs without running the code.
- Strict mode requires annotations and enables extra checks.
- Narrow unions with None checks, `isinstance` and `match`.
- `Literal`, `TypedDict` and `assert_never` make the types precise and complete.
