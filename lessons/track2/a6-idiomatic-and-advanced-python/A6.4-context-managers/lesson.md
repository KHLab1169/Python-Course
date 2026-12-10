# Context managers

with statements, __enter__ and __exit__, and @contextmanager.

## Idea

A **context manager** runs setup code before a block and cleanup code after it, no matter how the block ends: normally, through `return`, or with an exception. The `with` statement is how you use one: `with open(path) as f:` guarantees the file is closed. The same shape fits locks (acquire/release), database transactions (commit or roll back), temporary directories, changing the working directory, and timing a block.

Any class can be a context manager by defining `__enter__` and `__exit__`. `__enter__` runs at the start, and its return value is what `as` binds. `__exit__(exc_type, exc, traceback)` runs at the end; if the block raised, the three arguments describe the exception, otherwise they are all None. Returning True from `__exit__` **suppresses** the exception, which should be rare and deliberate.

For most cases, `contextlib.contextmanager` is simpler: write a generator function that does the setup, `yield`s once (the yielded value is the `as` target), and does the cleanup afterwards. Put the `yield` inside `try`/`finally` so cleanup happens even when the block fails. `contextlib` also provides ready-made helpers: `suppress(FileNotFoundError)`, `redirect_stdout`, `chdir` (3.11+) and `ExitStack` for a variable number of managers.

## How

- Class: `__enter__(self)` returns the `as` value; `__exit__(self, exc_type, exc, tb)` cleans up.
- Return True from `__exit__` only to intentionally swallow an exception.
- `@contextmanager` generator: setup; `try: yield value` / `finally: cleanup`.
- Several at once: `with open(a) as f, open(b) as g:`.
- `contextlib.suppress(...)`, `redirect_stdout(buffer)`, `chdir(path)`, `ExitStack()`.

## Common mistakes

**No `try`/`finally` around the `yield`.** If the block raises, cleanup never runs.

**Returning True from `__exit__` by accident.** Every exception in the block silently disappears.

**Manual cleanup with `close()` calls.** An exception skips them. Use `with`.

## Key points

- `with` guarantees cleanup however the block ends.
- `__enter__` returns the `as` value; `__exit__` sees any exception.
- `@contextmanager` with `try: yield` / `finally:` is the easy way to write one.
- `contextlib` has `suppress`, `redirect_stdout`, `chdir` and `ExitStack`.
