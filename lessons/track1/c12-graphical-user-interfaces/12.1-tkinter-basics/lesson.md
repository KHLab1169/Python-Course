# Tkinter basics

A window, labels, buttons and entry fields, and arranging widgets with pack and grid.

## Idea

A **graphical user interface** (GUI) shows windows, buttons and text boxes instead of a terminal. Python ships with **Tkinter**, a simple toolkit that works on Windows, macOS and Linux without installing anything. A Tkinter program builds its window out of **widgets**: `Label` shows text, `Button` runs a function when clicked, `Entry` is a one-line text box, `Text` a multi-line one.

The structure of every Tkinter program is the same. Create the main window with `tk.Tk()`, create widgets inside it, place them with a **geometry manager**, then call `window.mainloop()`. That last call hands control to Tkinter: it waits for the user to do something and calls your functions in response. Code after `mainloop()` runs only when the window closes.

Two geometry managers cover most needs. `pack()` stacks widgets top to bottom (or side by side with `side="left"`). `grid(row=, column=)` places them in a table, which suits forms. Do not mix the two in the same container. A good habit from the start: keep calculations in ordinary functions that do not touch widgets, so you can test them without a window.

## How

- `import tkinter as tk`; `window = tk.Tk()`; `window.title("...")`.
- Widgets take their parent first: `tk.Label(window, text="Hi")`, `tk.Button(window, text="Go", command=func)`, `tk.Entry(window)`.
- Place every widget: `.pack()` or `.grid(row=0, column=1)`. A widget that is never placed does not appear.
- `command=func` (no brackets) tells a button which function to call later.
- Read an Entry with `.get()`; change a Label with `.config(text="...")`.
- `window.mainloop()` starts the event loop; it is the last line.

## Common mistakes

**Writing `command=func()`.** The brackets call the function immediately and pass its result. Write `command=func`.

**Forgetting to place a widget.** Without `.pack()` or `.grid()` it exists but is invisible.

**Mixing pack and grid in the same window.** Current Tkinter refuses with a TclError (older versions could hang). Use one per container (frames can each use their own).

**Putting code after `mainloop()` and expecting it to run.** It runs only after the window closes.

## Key points

- Tkinter builds windows from widgets: Label, Button, Entry, Text and more.
- Place each widget with `pack` or `grid`, then start `mainloop()` last.
- Buttons take `command=function` without brackets.
- Keep logic in plain functions so it can be tested without a window.
