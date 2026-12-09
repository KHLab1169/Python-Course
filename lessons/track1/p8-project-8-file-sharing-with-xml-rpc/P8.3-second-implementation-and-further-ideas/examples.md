# Examples for P8.3

## Worked example: A tiny command shell with cmd.Cmd

Each do_ method becomes a command, and its docstring is shown by the built-in help command. In a real program you call shell.cmdloop() to keep reading commands from the keyboard.

## Example 1: A command shell with cmd.Cmd

Each `do_` method became a command, unknown commands get a standard reply, and `help fetch` prints the method's docstring. Normally you call `shell.cmdloop()` to read commands from the keyboard; `onecmd` feeds them in here so the example runs by itself.

## Example 2: Error codes and the folder check

Only the file inside the shared folder is served. Climbing out with `..` and asking for an absolute path are both refused with ACCESS_DENIED, which is a different answer from a file that simply does not exist.
