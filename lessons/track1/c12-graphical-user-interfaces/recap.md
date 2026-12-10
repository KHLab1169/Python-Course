# Recap: Graphical user interfaces

## Summary

- Every Tkinter program creates a Tk window, adds widgets, places them with pack or grid, and ends with mainloop().
- Labels show text, Entry widgets take one line of input, Buttons run a function, and Text holds many lines.
- A button's command is a function name without brackets; Tkinter calls it on each click.
- bind connects events such as key presses and mouse clicks to functions that receive an event object.
- Keeping the real work in plain functions makes a GUI program easy to test.

## Functions

| Call | What it does |
| --- | --- |
| tk.Tk() | Creates the main window. |
| window.title(text) / window.mainloop() | Sets the window title, and starts waiting for events. |
| tk.Label(parent, text=...) | Shows text. |
| tk.Button(parent, text=..., command=func) | A button that calls func when clicked. |
| tk.Entry(parent) / entry.get() | A one-line text box, and the text typed in it. |
| tk.Text(parent) / text.get('1.0', 'end-1c') | A multi-line text area, and its full content. |
| widget.pack() / widget.grid(row=, column=) | Places a widget in a stack or in a table. |
| widget.config(option=value) | Changes a widget after it was created. |
| tk.IntVar() / tk.StringVar() | Values that widgets can watch and display. |
| widget.bind('<Event>', func) | Calls func with an event object when the event happens. |
| tk.Frame(parent) | An invisible container for grouping widgets. |
| messagebox.showerror(title, message) | Pops up an error dialog. |

## Next

Files work for small amounts of data; the next chapter stores and searches data in a real database with SQLite.
