# Examples for A3.6

## Worked example: Levels, format and named loggers

Pass values as arguments instead of building an f-string, so the message is only formatted if it is actually emitted. Dotted logger names form a tree, so you can quieten one noisy part of an app.

## Example 1: Logger hierarchy and two handlers with different levels

Both loggers are children of "shop", so their records travelled up to its two handlers. The console handler only lets warnings through, while the second handler (standing in for a log file) records everything. One record, two destinations, two levels.

## Example 2: Settings from the environment, with dictConfig

The same code logged more or less depending only on the environment, and an invalid value fell back to INFO with a message instead of crashing. Passing the environment in as a dictionary makes the function easy to test; the real program calls `setup_logging(os.environ)`.
