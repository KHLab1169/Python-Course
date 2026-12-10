# Shared fixtures

Move shared setup to conftest.py and use monkeypatch for env vars and the working directory.

## Hints

- Anything two or more test files need goes in conftest.py next to them. pytest loads it automatically; never import from it.
- monkeypatch.setenv and monkeypatch.delenv change environment variables for one test and restore them afterwards. Use delenv(name, raising=False) to start from a clean state.
- monkeypatch.chdir(folder) changes the working directory for one test. Combine it with tmp_path to build a fake project tree.

## Explanation

monkeypatch undoes every change when the test ends, so a test that sets API_KEY cannot leak it into the next test, which is the classic cause of tests that pass alone and fail together. Clearing variables first matters too: without it, a variable set in your own shell or in CI changes the result. Fixtures in conftest.py can use other fixtures, as project does with tmp_path and monkeypatch.

## Checklist

- Move shared setup to conftest.py and use monkeypatch for env vars and the working directory
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
