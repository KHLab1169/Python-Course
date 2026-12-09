# else, finally and exceptions in functions

Running code only when nothing went wrong with else, always running cleanup with finally, and how exceptions travel up through function calls.

## Idea

A try statement has two more optional parts. An **else** block runs only if the try block finished **without** an exception. It is the place for code that should run on success but whose own errors you do not want to catch: keeping it out of the try block means a bug there is not mistaken for the error you were handling.

A **finally** block runs **no matter what**: after success, after a handled exception, after an unhandled one, even after a `return` inside the try block. It is for cleanup that must always happen: closing a file or connection, releasing a lock, putting a setting back. (The `with` statement in chapter 11 does this automatically for files.)

Exceptions also travel through function calls. If a function does not handle an exception, it passes up to whoever called it, then to their caller, and so on: the **call stack** unwinds until a matching except is found. That is why the traceback lists several lines: it shows the path the exception took. It also means the best place to handle an error is often not where it happens, but higher up where you know what to do about it.

## How

- Full form: `try:` / `except ...:` / `else:` / `finally:` (except and finally can each be used alone with try).
- `else` runs only when no exception was raised in the try block.
- `finally` always runs, even if the try or except block returns or raises.
- An unhandled exception moves up to the caller; each level can catch it or let it pass.
- `raise` on its own inside an except block re-raises the current exception after, for example, logging it.
- `raise NewError(...) from error` replaces an exception while keeping the original as its cause.

## Common mistakes

**Putting success-only code inside the try block.** Errors from it get caught by the wrong except. Move it to `else`.

**Doing cleanup only on success.** If an exception happens, the cleanup is skipped. Put it in `finally` (or use `with`).

**Returning from `finally`.** A `return` there swallows any exception in flight. Use `finally` for cleanup only.

**Catching an error too low down.** If a helper cannot sensibly recover, let the exception travel up to code that can.

## Key points

- `else` runs when the try block succeeded; `finally` always runs.
- Use `finally` (or `with`) for cleanup that must happen.
- Unhandled exceptions travel up through callers until something catches them.
- Handle errors at the level that knows what to do; re-raise with plain `raise` after logging.
