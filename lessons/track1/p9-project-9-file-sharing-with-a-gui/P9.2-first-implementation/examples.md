# Examples for P9.2

## Worked example: Filling a list from a folder

Clearing the list before refilling it means you can call refresh as often as you like without getting duplicates. Calling refresh() once before mainloop fills the list straight away.

## Example 1: The window wired to the peer

The window never talks XML-RPC itself: it calls the node, then rereads the folder so the list always shows what is really there. The same `on_fetch` handles both the button and the Enter key, which is why it accepts an optional `event` argument.

## Example 2: The refresh logic, without a window

Reading the folder each time keeps the list honest: new files appear, and hidden files and subfolders are left out. Because it is a plain function, it can be tested without tkinter and then called from `refresh`.
