# tmp_path

Test your file tools with tmp_path and never touch real files.

## Hints

- Your functions should accept a path argument rather than a hard-coded filename, so a test can point them at a file inside tmp_path.
- Write a fixture that creates a small file with known content in tmp_path and returns its path. Work out the expected counts by hand first.
- Cover the edges: an empty file, a missing file (pytest.raises(FileNotFoundError)), and that the source file is unchanged after copying.

## Explanation

Every test gets a fresh tmp_path folder that pytest creates and later cleans up, so nothing touches your real files and no test sees another's leftovers. The fixture holds the setup in one place, and tests that ask for both poem and tmp_path receive the same folder. A common mistake is working out expected values by running the code; compute them by hand so the test can catch a bug.

## Checklist

- Test your file tools with tmp_path and never touch real files
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
