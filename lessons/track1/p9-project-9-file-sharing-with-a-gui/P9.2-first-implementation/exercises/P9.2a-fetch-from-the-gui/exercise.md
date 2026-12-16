# Fetch from the GUI

Start the peer in a background thread and fetch the requested file when the button is clicked, showing errors in a message box.

## Hints

- Turn the window into a class that inherits from tk.Tk, so the peer, the secret and the widgets can all be attributes of self.
- In __init__, start a Node from node.py in a background thread exactly as in P8.2b, keep a ServerProxy to it, and introduce it to the peers listed in a file.
- The Fetch button calls a method that reads the entry and calls self.peer.fetch(name, self.secret) inside try/except Fault, showing errors with messagebox.showerror.

## Explanation

The window only collects input and shows results; all the file sharing still happens in the Node you wrote in Project 8. Keeping those two jobs apart is what made adding a GUI possible without touching the networking code. protocol("WM_DELETE_WINDOW", ...) runs your clean-up code when the window's close button is clicked. One thing to notice: while a fetch is running the window cannot redraw, which P9.3 fixes.

## Checklist

- Start the peer in a background thread and fetch the requested file when the button is clicked, showing errors in a message box
- The peer runs in a background thread, and the window only collects input and shows results
- A failed fetch shows a message box instead of a traceback, and closing the window stops the program
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
