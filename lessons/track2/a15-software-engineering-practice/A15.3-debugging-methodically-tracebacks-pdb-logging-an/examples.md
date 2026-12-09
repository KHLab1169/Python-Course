# Examples for A15.3

## Worked example: Reading a traceback and leaving a log behind

Read a traceback from the bottom: the last line names the error, and the frame just above it is where it happened (hourly_rate, not payroll). Log messages with %s arguments instead of f-strings so the text is only built when the level is enabled, and log what you would want to know at 3 a.m.: which record, and what was skipped. In an editor or terminal, breakpoint() at that line drops you into pdb to inspect the values.

## Example 1: Narrowing a bug with assertions and a failing test

The first two cases pass, which is how the bug survived: it only shows when the total does not divide evenly. The assertion states the property that must always hold (the shares add up to the total) and its message includes the inputs, so the failure explains itself. That failing case becomes a permanent test alongside the fix.

## Example 2: Logging levels, and a traceback kept in the log

At INFO level the debug lines cost almost nothing and stay silent; switching one logger to DEBUG turns on the detail without editing the function. The warning names the row and the value, which is what you need to fix the data. Inside an except block, `log.exception("message")` would also record the full traceback.
