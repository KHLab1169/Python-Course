# Plan the GUI

What the window needs (a query box, a fetch button, a file list) and how it talks to the peer you already wrote.

## Idea

The ninth project puts a **graphical interface** on the file-sharing peer from project 8. Plan the window first: a text box for the file name, a **Fetch** button, a list of the files you already have, and a status line. Sketching it on paper takes a minute and settles what the code needs.

The key design decision is to **separate the interface from the logic**. The peer code already knows how to fetch files; the window should only collect input, call that code, and show the result. Keeping them apart means the logic can be tested without a window, and the window could be swapped for a web page without touching the peer.

The GUI uses **tkinter**, which comes with Python. Every tkinter program follows the same shape: create the main window (`tk.Tk()`), create **widgets** (labels, entries, buttons, lists) and place them with a layout manager (`pack` or `grid`), connect buttons to functions with `command=`, and start the **event loop** with `mainloop()`. From then on, your functions run only when the user does something.

## How

- Sketch the window: entry, button, file list, status line.
- Keep peer logic in its own class; the GUI only calls it.
- `root = tk.Tk()`; widgets: `tk.Label`, `tk.Entry`, `tk.Button`, `tk.Listbox`.
- Place widgets with `.pack(...)` or `.grid(row=..., column=...)`.
- `tk.Button(root, text="Fetch", command=on_fetch)` connects a click to a function.
- `root.mainloop()` starts the event loop.

## Common mistakes

**Putting network code inside button handlers.** The logic becomes untestable. Call a separate class.

**Forgetting `mainloop()`.** The window appears and vanishes at once, or never appears.

**Mixing `pack` and `grid` in the same container.** tkinter can hang. Pick one per container.

## Key points

- Sketch the window before writing it.
- Keep the interface separate from the logic it calls.
- tkinter: create widgets, place them, connect commands, run `mainloop()`.
- Test the logic without the window, using a stand-in if needed.
