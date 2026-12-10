# Errors and exceptions

try/except/else/finally, raising, custom exception classes and reading stack traces.

## Idea

**Exceptions** are Python's way of reporting that something could not be done: a missing file, a bad number, a key that does not exist. When one is raised, Python unwinds the call stack until some code **handles** it with `try`/`except`; if nothing does, the program stops with a traceback.

The full statement has four parts. `try` holds the code that may fail. `except SomeError as e` handles that specific error. `else` runs only if no exception happened, which keeps the `try` block small and avoids catching errors from code you did not mean to protect. `finally` always runs, error or not, and is the place for cleanup (though a `with` block usually does cleanup better).

Catch **specific** exceptions, as close as possible to where you can do something useful about them. A bare `except:` or `except Exception:` hides bugs like typos. Raise your own errors with `raise ValueError("clear message")`, and define **custom exception classes** for your program's own failure modes, subclassing `Exception` (or a more specific built-in). Inside an `except` block, `raise NewError(...) from e` chains the original cause into the traceback.

## How

- `try:` / `except (TypeError, ValueError) as e:` / `else:` / `finally:`.
- Keep `try` blocks small; put follow-up work in `else`.
- Catch specific exceptions; let unexpected ones propagate.
- `raise ValueError("amount must be positive")` with a helpful message.
- `class InsufficientFunds(Exception): ...` for domain errors; add attributes if callers need details.
- `raise ConfigError("bad config") from e` keeps the original cause.

## Common mistakes

**`except:` or `except Exception: pass`.** It silently swallows real bugs. Catch what you expect.

**Huge `try` blocks.** You end up catching errors from the wrong line. Keep them small and use `else`.

**Raising bare `Exception("...")`.** Use a specific built-in or your own class so callers can catch it precisely.

## Key points

- `try`/`except`/`else`/`finally`: protect, handle, continue, clean up.
- Catch specific exceptions near where you can act on them.
- Define custom exception classes for your domain; give them good messages.
- `raise ... from e` preserves the original cause.
