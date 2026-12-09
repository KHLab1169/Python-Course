# Examples for P9.1

## Worked example: A window that reacts to a button

command=greet hands the function itself to the button; there are no brackets, because Tkinter calls it later, when the button is clicked. Nothing appears until mainloop() starts.

## Example 1: The planned window, without the networking

`grid` places widgets in rows and columns, which suits form-like layouts. Clicking the button calls `on_fetch`, which reads the entry and updates the list and status. The networking will be plugged into that one function. Run this on your own computer; this page cannot open windows.

## Example 2: Logic that the window will call, tested on its own

The window only needs to call `peer.fetch(name)` and show the returned message. Building against a stand-in like this lets you test every case (success, already have it, not found) before the GUI exists; later the real peer class replaces it.
