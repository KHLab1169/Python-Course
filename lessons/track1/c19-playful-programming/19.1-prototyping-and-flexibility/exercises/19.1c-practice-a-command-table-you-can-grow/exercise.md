# Practice: A command table you can grow

Python makes it easy to start rough and stay flexible. One habit that helps: instead of a long if/elif chain, keep commands in a dict that maps a name to a function, so a new command is one new entry.

Specification: run(lines) processes a list of commands for a counter that starts at 0, and returns the list of lines printed.
- "add N" and "sub N" change the counter by the whole number N; "show" prints the counter as text; "reset" sets it to 0.
- Commands are matched case-insensitively and surrounding spaces are ignored; empty lines are skipped.
- An unknown command prints "unknown: WORD", and a missing or non-numeric N prints "bad number: LINE"; processing continues either way.
- Keep the commands in a dict COMMANDS mapping each name to a function.

Example: run(["add 5", "sub 2", "show", "jump", "show"]) returns ["3", "unknown: jump", "3"].

## Hints

- Write one small function per command, each taking the counter and the argument text and returning the new counter.
- COMMANDS = {"add": ..., "sub": ..., "reset": ...}; look the name up with in, and call the function you find.
- Check the number before converting: arg.lstrip("-").isdigit() accepts 5 and -6 but not x or an empty string.

## Explanation

A dispatch table turns adding a command into adding a dict entry, and the same table can drive a help message or tab completion. It is the shape of many real programs: the subcommands of git or pip, the routes of a web framework (lesson 15.2), the handlers of a chat server. Keeping each command a small function also makes each one testable on its own, which matters once the rough prototype starts to grow.
