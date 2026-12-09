# First implementation

Connect the window to your peer so fetches happen from the GUI.

## Idea

The first implementation connects the window to the real peer. When the program starts, it launches the peer's XML-RPC server in a background thread (exactly as the command-line client did) and builds the window. Clicking **Fetch** calls the peer's `fetch` method with the typed name, then refreshes the file list by reading the shared folder again.

Errors must be shown in the window, not in a terminal the user may not even see. A `try`/`except` around the call turns a `Fault` or a connection problem into a friendly message box with `tkinter.messagebox.showerror`, or a red status line.

Small touches matter in a GUI: pressing **Enter** in the text box should work like clicking the button (`entry.bind("<Return>", ...)`), the box should be cleared after a successful fetch, and the list should show the files sorted. Each is one or two lines.

## How

- Start the peer server in a daemon thread before `mainloop()`.
- In the button handler: read the entry, call the peer, refresh the list, report the result.
- Refresh with `listbox.delete(0, "end")` then `insert` each name from the folder.
- `entry.bind("<Return>", lambda event: on_fetch())` lets Enter trigger a fetch.
- Show errors with `messagebox.showerror(title, message)` or the status line.

## Common mistakes

**Printing errors to the terminal.** GUI users never see them. Show them in the window.

**Updating the list by hand after each fetch.** It drifts from what is really in the folder. Reread the folder.

**Different code paths for Enter and the button.** Use one handler for both.

## Key points

- Start the peer in a background thread, then run the window.
- The button handler calls the peer and refreshes the list from the folder.
- Show errors in the window with a message box or status line.
- Bind Enter to the same handler as the button.
