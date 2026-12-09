# Examples for P5.3

## Worked example: Splitting a command from its argument

partition always returns three parts, even when there is no space, so unpacking never fails. Looking the command up by name (in a dictionary or with getattr) avoids a long if/elif chain.

## Example 1: Splitting a command from its argument

`partition` always returns three parts, even when there is no argument, so unpacking never fails. A line that does not start with `/` is an ordinary chat message.

## Example 2: Commands and rooms, without the networking

The command logic is plain Python, tested here without any sockets: in the real server, `inbox.append` becomes `writer.write`. Cy's message reaches nobody because the kitchen is empty, and the unknown `/dance` gets the list of commands.
