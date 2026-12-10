# Logging

Recording what your program does with the logging module instead of print, log levels, and logging to a file.

## Idea

`print` is fine for quick checks, but real programs need a record of what they did, especially when something goes wrong at 3 a.m. on a server. The **logging** module provides that: messages with a **level** that says how important they are, a timestamp, the part of the program they came from, and a destination you choose (the screen, a file, or both).

The levels, from least to most serious, are DEBUG (details for developers), INFO (normal progress), WARNING (something unexpected, but the program carries on), ERROR (something failed) and CRITICAL (the program may not be able to continue). You set a **threshold**: at INFO, debug messages are skipped; switch to DEBUG while hunting a bug and they all appear, without touching the code that writes them.

`logging.basicConfig(...)` sets everything up in one call: level, format (for example `"%(asctime)s %(levelname)s %(message)s"`) and an optional `filename`. In larger programs, each module gets its own logger with `logging.getLogger(__name__)`, so messages show where they came from. Inside an `except` block, `logger.exception("message")` logs the error together with its full traceback.

## How

- `logging.basicConfig(level=logging.INFO, format="...", filename="app.log")`, once, at program start.
- `logging.debug`, `info`, `warning`, `error`, `critical`; `exception` inside `except` adds the traceback.
- Messages below the threshold level are ignored, so leave debug messages in the code.
- Format fields: `%(asctime)s`, `%(levelname)s`, `%(name)s`, `%(message)s`.
- `logger = logging.getLogger(__name__)` per module.
- Pass values as arguments: `logger.info("saved %d rows", n)`, so formatting only happens when the message is shown.

## Common mistakes

**Calling `basicConfig` after logging already started.** Only the first configuration takes effect. Call it once, at the start.

**Building messages with f-strings.** They are formatted even when the level hides them. Pass arguments: `log.debug("x=%s", x)`.

**Logging errors without the traceback.** Use `log.exception(...)` inside `except`.

**Everything at one level.** If every message is WARNING, nothing stands out. Use the levels for what they mean.

## Key points

- Logging records messages with a level, time and source, to the screen or a file.
- The threshold level decides what is shown; debug messages can stay in the code.
- Configure once with `basicConfig`; use `getLogger(__name__)` per module.
- `log.exception` inside `except` saves the traceback.
