# Project: test suite and CI

Automated checks on every push.

## Idea

The project gives the library system a **test suite and continuous integration**: tests that run automatically on every push, so a broken change is caught within minutes, before it is merged.

Organise the suite like the code. `tests/` mirrors `src/`, shared fixtures live in `conftest.py` (a library with some books and members, a fixed "today"), and **factory fixtures** build exactly the data each test needs: a fixture that returns a function, `make_member(loans=3)`, keeps tests short and explicit. Cover the rules with parametrized tests, the boundaries (exactly three loans, due today versus yesterday), the error paths, and persistence round trips with `tmp_path`.

Then **CI**: a workflow file (GitHub Actions: `.github/workflows/ci.yml`) that, on each push and pull request, checks out the code, installs Python and the dependencies, and runs Ruff, mypy and pytest with coverage. A **matrix** runs the suite on several Python versions at once. Branch protection can then require a green run before merging. Add the CI badge to the README: a green badge tells visitors the project is cared for.

## How

- `tests/` mirrors `src/`; fixtures in `conftest.py`; factory fixtures for flexible data.
- Parametrize rules and boundaries; test error paths with `pytest.raises`.
- `pyproject.toml`: `[tool.pytest.ini_options]` with `testpaths`, `addopts = "--strict-markers"`.
- CI steps: checkout → setup Python → install → ruff → mypy → pytest --cov.
- Matrix over Python versions; require green CI before merging.

## Common mistakes

**Tests that depend on the real date.** They pass today and fail next month. Fix "today" in a fixture.

**CI that only runs tests.** Add lint, format and type checks so the whole bar is enforced.

**Ignoring a red build "for now".** Others then stop trusting CI. Fix or revert quickly.

## Key points

- Mirror `src/` in `tests/`; share fixtures in `conftest.py`; use factory fixtures.
- Test rules, boundaries, errors and round trips.
- CI runs lint, types and tests on every push, across a version matrix.
- Require green CI before merging; show the badge.
