# Replace print

Convert an earlier script from print to logging with levels, a format and a file handler.

## Hints

- Create one module-level logger with logging.getLogger(__name__) and replace each print with the call that matches its importance.
- Configure logging once, in the entry point, not inside library functions.
- Add a StreamHandler for the console and a FileHandler for the log file, each with its own level and formatter.

## Explanation

Library code only asks for a logger; the application decides where messages go, which is why setup_logging lives at the entry point. The console shows INFO and up while the file keeps DEBUG detail with timestamps. A common mistake is calling basicConfig in several modules: only the first call has any effect, which is confusing to debug.
