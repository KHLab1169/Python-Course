# Project: clean bill of health

Bring the library system up to a professional bar.

## Idea

The project brings the module 4 library system up to a **professional bar**: fully type-hinted, passing `mypy --strict`, clean under Ruff with a sensible rule set, formatted, with docstrings on every public function and a README that explains it. It is the kind of polish that makes code reviewers and future maintainers trust a codebase.

Work in passes, committing after each. **Format** first (`ruff format`), because it touches every file and makes later diffs readable. Then **lint** with `--fix`, and fix the remaining warnings by hand. Then **types**: turn on strict mode, annotate public functions first, and work through the errors file by file; most will be missing annotations and `None` cases that need narrowing, and a few will be real bugs. Finally **documentation**: docstrings with examples, and the README.

Put the configuration in `pyproject.toml` and the commands in pre-commit and CI, so the bar stays where you raised it. A common trick for legacy code is a per-module override (`[[tool.mypy.overrides]]`) that relaxes strictness only for files not yet converted, so new code is held to the full standard immediately.

## How

- Order: format → lint (`--fix`, then by hand) → type check (strict) → docs.
- One commit per pass, so each is easy to review.
- `[tool.mypy] strict = true`; overrides for not-yet-converted modules or untyped third-party packages.
- Fix `None` errors by narrowing or by changing the design so None is impossible.
- Add a `py.typed` marker file if others will import your typed package.

## Common mistakes

**Turning on everything at once in a big codebase.** You drown in errors. Go module by module, with overrides.

**Silencing type errors instead of reading them.** Some are real bugs.

**Mixing formatting changes with logic changes in one commit.** Reviews become impossible. Separate them.

## Key points

- Raise the bar in passes: format, lint, types, docs.
- Strict mypy with narrow, named overrides for legacy code.
- Many None errors are best fixed by changing the design.
- Keep the configuration in the project and enforce it in pre-commit and CI.
