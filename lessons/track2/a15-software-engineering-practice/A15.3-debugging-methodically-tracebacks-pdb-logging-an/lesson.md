# Debugging methodically: tracebacks, pdb, logging and bisecting

Read a traceback from the bottom up, step through code with breakpoint() and pdb, leave useful logging behind, and find the commit that broke something with git bisect.

## Idea

Debugging is a method, not a talent: **reproduce** the problem, **narrow** where it can be, form a **hypothesis**, test it, and only then fix. Start with the **traceback**, read from the bottom: the last line is the exception and message, the frame above it is where it was raised, and the frames above that show how the program got there. Most bugs are found by reading that carefully and asking "what value was this, and why?".

When reading is not enough, look inside the running program. `breakpoint()` pauses and opens **pdb**: `p name` prints a value, `n` runs the next line, `s` steps into a call, `c` continues, `w` shows the stack and `q` quits; `python -m pdb -c continue script.py` drops you in at the crash. Editors such as VS Code and PyCharm give the same thing with a mouse. For problems you cannot pause, such as servers and intermittent failures, rely on **logging**: `logging.getLogger(__name__)`, levels (DEBUG, INFO, WARNING, ERROR), and messages that say which record and what happened. Unlike print, logs can be turned up or down without changing code.

When something used to work, **git bisect** finds the commit that broke it by binary search: mark one good commit and one bad one, and git checks out the middle for you to test, halving the range each time. Ten tests cover a thousand commits, and `git bisect run pytest tests/test_bug.py` does it unattended. Finally, write a failing test that reproduces the bug before fixing it: the test proves the fix and keeps the bug from coming back.

## How

- Read tracebacks bottom-up: the error, then the frame where it happened.
- `breakpoint()` then `p`, `n`, `s`, `c`, `w`, `q` in pdb; or `python -m pdb -c continue script.py`.
- Use `logging` with levels and `%s` arguments; `log.exception("...")` inside except records the traceback.
- `git bisect start; git bisect bad; git bisect good <commit>`, test, repeat; `git bisect run <command>` automates it.
- Reproduce with a failing test first, then fix.

## Common mistakes

**Changing code before reproducing the bug.** You cannot know whether you fixed it.

**Reading only the top of the traceback.** The error and its location are at the bottom.

**Leaving print statements behind.** Use logging, which has levels and can stay.

**Fixing without a test.** The same bug returns in six months.

## Key points

- Reproduce, narrow, hypothesise, test, fix.
- breakpoint() and pdb let you inspect a running program.
- Logging is print with levels, names and an off switch.
- git bisect finds the breaking commit in about log2(n) tests.
