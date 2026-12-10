# Documentation, type checkers and project tooling

Docstrings that tools can read, Sphinx and MkDocs sites, doctest, the type checkers mypy, pyright and pyre, the formatters black, yapf and ruff format, and running checks on several Python versions with tox or nox.

## Idea

Code is read far more often than it is written, and much of that reading happens through tools. **Docstrings** are the documentation those tools read: `help()`, editors' hover pop-ups, and documentation generators. Pick one style and use it everywhere; the **Google style** (`Args:`, `Returns:`, `Raises:` sections) and the **NumPy style** are both understood by **Sphinx** (through its napoleon extension) and by **MkDocs** with mkdocstrings, which turn docstrings and Markdown pages into a searchable documentation site. **doctest** runs the `>>>` examples inside docstrings, so the examples cannot silently go out of date.

**Type checkers** read your type hints and find bugs without running the code: `mypy` (the original), `pyright` (Microsoft's, fast, and the engine behind VS Code's Pylance), and `pyre` (Meta's). They catch the classic errors, such as passing `None` where a value is required or misspelling an attribute, and they make refactoring safer. **Formatters** end style debates: `black` and `ruff format` (nearly identical output) are the common choices, `yapf` is configurable and older. **Linters** such as ruff flag likely bugs and unused code, and many teams run all of these as pre-commit hooks and in CI.

**tox** and **nox** run the same commands (tests, linting, type checks, docs builds) in fresh virtual environments, often against several Python versions, so "works on my machine" becomes "works on 3.11, 3.12 and 3.13". tox is configured in an ini or toml section, nox in a Python file (`noxfile.py`). In CI, a version matrix often does the same job, but tox or nox lets every developer run exactly what CI runs.

## How

- Every public function and class gets a docstring: one summary line, then Args, Returns and Raises.
- Put runnable `>>>` examples in docstrings and run them with `pytest --doctest-modules`.
- Run a type checker in CI: `mypy src` or `pyright`; start lenient and tighten over time.
- Format with `ruff format` or `black`, lint with `ruff check`, and run them as pre-commit hooks.
- Use tox or nox to run tests, lint and type checks in clean environments on each supported Python version.

## Common mistakes

**Docstrings that repeat the function name.** Say what it does, what each argument means (with units) and what it returns or raises.

**Examples in docs that are never run.** They rot; make them doctests.

**Adding a type checker at full strictness to an old codebase.** Thousands of errors get ignored; start lenient and tighten module by module.

**Arguing about formatting in code review.** Let a formatter decide and enforce it in CI.

## Key points

- Docstrings are read by help(), editors, Sphinx and MkDocs; pick one style.
- doctest keeps examples honest.
- mypy, pyright and pyre find type errors without running code.
- black or ruff format for formatting; tox or nox to run checks on several Python versions.
