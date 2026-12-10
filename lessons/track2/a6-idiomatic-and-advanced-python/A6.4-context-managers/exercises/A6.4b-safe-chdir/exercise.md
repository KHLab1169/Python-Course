# Safe chdir

A context manager that changes directory and always restores it, even after an exception.

## Hints

- Remember the current directory with os.getcwd() before changing it.
- Use @contextmanager and put os.chdir(old) in a finally block.
- Test it by raising inside the with block and checking os.getcwd() afterwards.

## Explanation

The finally block runs whether the body finishes or raises, so the original directory always comes back. os.chdir must happen before the try, so a bad path fails without trying to restore anything. Python 3.11+ ships this as contextlib.chdir, but writing it yourself shows the pattern.
