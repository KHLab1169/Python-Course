# Logging and configuration

The logging module, levels, handlers, formatters, and reading settings from the environment.

## Idea

`logging` gives a program a record of what it did, with levels, timestamps and sources, sent wherever you choose. Four kinds of object cooperate. **Loggers** are what your code calls (`log.info(...)`); they are named and arranged in a hierarchy by dots, so `app.db` is a child of `app`. **Handlers** decide where records go: the console, a file, a rotating file, syslog. **Formatters** decide what a line looks like. **Levels** and **filters** decide what passes.

Messages flow up the hierarchy: a record logged on `app.db` is passed to `app`'s handlers and then the root logger's. So the standard setup is simple: each module calls `logging.getLogger(__name__)`, and only the program's entry point configures handlers, once. Libraries should never configure logging themselves.

**Configuration** belongs outside the code. The twelve-factor convention reads settings from **environment variables**: `LOG_LEVEL=DEBUG python app.py` turns on detail for one run without editing anything. `os.environ.get("LOG_LEVEL", "INFO")` with validation gives a safe default. For several handlers or per-module levels, `logging.config.dictConfig` takes the whole setup as a dictionary, which can itself be loaded from a file.

## How

- `log = logging.getLogger(__name__)` in each module; configure only in `main`.
- Levels: DEBUG < INFO < WARNING < ERROR < CRITICAL; logger and handler levels both filter.
- `logging.basicConfig(level=..., format=...)` for simple programs; `dictConfig` for several handlers.
- `RotatingFileHandler(path, maxBytes=..., backupCount=...)` keeps log files from growing forever.
- Read settings from the environment: `os.environ.get("LOG_LEVEL", "INFO").upper()`.
- Lazy formatting: `log.debug("rows=%d", n)`.

## Common mistakes

**Configuring logging inside library modules.** It fights the application's setup. Only `main` configures.

**Adding handlers every time a function runs.** Each record is then printed several times. Configure once.

**Hard-coding settings that differ between machines.** Read them from the environment.

## Key points

- Loggers (named, hierarchical) → handlers (where) → formatters (how), filtered by levels.
- `getLogger(__name__)` per module; configure once at the entry point.
- Different handlers can have different levels.
- Read settings like LOG_LEVEL from the environment, with validation and defaults.
