# Examples for P5.2

## Worked example: Reading lines until the other side hangs up

readline returns an empty bytes object, b'', once the other side has closed the connection. A while loop on the result is the standard way to read until a user leaves.

## Example 1: A working broadcast chat, tested with two clients

Ada sees Ben join, his message and his departure, but not her own lines. The `finally` block ran when Ben's connection closed, which is what produced "* Ben left". Scripted clients make the test repeatable.

## Example 2: Reading lines until the other side hangs up

`readline` returns each line in turn and then an empty bytes object once the connection is closed, which ends the `while` loop. That empty result is the signal a chat server uses to know someone has left.
