# Examples for A8B.4

## Worked example: A command-line tool, tested completely

`main(argv)` returns its exit code instead of calling `sys.exit`, so the tests call it like a function. Each test checks the code, stdout and stderr together; the last one also checked the warning logged for a blank line, with `caplog`.

## Example 1: Patch where the name is used

`report.py` imported `now` with `from clock import now`, so it has its own name for it. The first test replaced `clock.now`, which `report` no longer looks at, and failed with the real time. The second replaced `report.now`, the name the code actually calls, and passed.
