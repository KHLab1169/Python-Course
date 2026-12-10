# Examples for 19.3

## Worked example: Messages with levels

Each message has a level: DEBUG, INFO, WARNING, ERROR or CRITICAL. basicConfig sets the lowest level that is shown, so you can switch detailed messages on and off without deleting them. Here the output goes to the screen (stdout); by default it goes to the error stream.

## Example 1: Levels and the threshold

At INFO the debug message is skipped; the warning stands out by level. After lowering the threshold to DEBUG, the hidden detail appears without any change to `brew` itself. The logger's name shows which part of the program spoke.

## Example 2: Logging to a file, with tracebacks

Every message went to `app.log` with a time. `log.exception` recorded the full traceback under the error, which is exactly what you need to investigate a failure later. The print loop cuts off the time so the output here is the same on every run.
