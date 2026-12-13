# Plugins and speed

Run a suite on every CPU core with pytest-xdist and fix what breaks when tests run in parallel, measure branch coverage with pytest-cov and fail the run below a threshold, find the slowest tests with --durations, and write a small plugin of your own in conftest.py.

## Idea

pytest is built from plugins: even its own features (markers, fixtures, the terminal report) are plugins, and anything installed from PyPI whose name starts with `pytest-` can add options, fixtures and hooks. Three are in almost every professional project.

**pytest-xdist runs tests in parallel.** `pytest -n auto` starts one worker process per CPU core and hands tests out between them. A suite of 2,000 tests taking four minutes can drop below one. But parallel runs expose hidden coupling: each worker is a separate process with its own memory, and tests run in an order you don't choose. Tests that relied on a module-level variable set by an earlier test, wrote to the same file in the working folder, or started a server on a fixed port now fail at random. The fixes are the habits from earlier lessons: `tmp_path` instead of shared files, fixtures instead of globals, port 0 (let the system pick a free port) instead of a fixed one. A suite that passes under `-n auto` is a suite whose tests are independent.

**pytest-cov measures coverage.** A8.4 used coverage.py directly; the plugin wires it into pytest. `--cov=mypackage --cov-branch` measures which lines and which branches of `if` statements ran, `--cov-report=term-missing` lists the line numbers that never ran, and `--cov-fail-under=90` fails the run below 90%. Coverage shows what your tests **didn't** touch; a high number doesn't prove the touched code is checked properly, so read the missing lines rather than chasing the percentage.

**`--durations=10` shows where the time goes.** It lists the slowest test phases (setup, call, teardown). Often one fixture with the wrong scope or one `time.sleep` costs more than everything else together.

**Your own plugin in conftest.py.** Hooks are functions with special names that pytest calls at points in a run. `pytest_addoption(parser)` adds a command-line option; `pytest_collection_modifyitems(config, items)` can change the collected tests, for example adding a skip mark to slow tests unless `--runslow` was given. That's the classic plugin, and it takes ten lines.

## How

- `pip install pytest-xdist pytest-cov` (or `uv add --dev ...`).
- `pytest -n auto`; `-n 4` for four workers; `--dist loadfile` keeps each file's tests on one worker.
- `pytest --cov=pkg --cov-branch --cov-report=term-missing --cov-fail-under=90`.
- `pytest --durations=10` (add `--durations-min=0.1` to hide fast ones).
- In conftest.py: `def pytest_addoption(parser): parser.addoption("--runslow", action="store_true", help="...")`.
- `def pytest_collection_modifyitems(config, items):` add `pytest.mark.skip(reason=...)` to items with the slow marker unless `config.getoption("--runslow")`.
- `pytest --trace-config` or `pytest -VV` lists the installed plugins.

## Common mistakes

**Making a suite parallel without making it independent.** Failures that come and go under `-n auto` are the suite telling you tests share something. Fix the sharing; don't drop the `-n`.

**Chasing a coverage number.** Tests written only to touch lines raise the number without checking anything. Use the missing-lines report to find untested behaviour, then test that behaviour.

**A fixed port or folder in a fixture.** It works alone and collides with itself under xdist. Use port 0 and `tmp_path`, or include the worker id (`worker_id` fixture from xdist) in the name.

**Installing plugins nobody declared.** A plugin installed only on your computer changes how tests run there and nowhere else. Declare test plugins in the project's dev dependencies.

## Key points

- `pytest -n auto` (pytest-xdist) uses every core, and only works if tests are independent.
- `--cov --cov-branch --cov-report=term-missing --cov-fail-under=N` (pytest-cov) measures and gates coverage.
- `--durations=10` finds the slow tests and fixtures.
- Hooks in conftest.py make small plugins: `pytest_addoption` and `pytest_collection_modifyitems` give you `--runslow`.
