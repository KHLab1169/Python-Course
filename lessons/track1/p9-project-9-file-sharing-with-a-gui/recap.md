# Recap: Project 9: File sharing with a GUI

## Summary

- Design the window on its own first, then connect it to code you have already tested.
- Widgets react to people through command= on buttons and bind() for keys and other events.
- A class that inherits from tk.Tk keeps the window, its widgets and the peer together.
- A StringVar linked to a Label is an easy status line.
- Slow work goes in a thread; results come back through a queue that the main thread checks with after().

## Functions

| Call | What it does |
| --- | --- |
| tk.Tk(), mainloop() | Creates the main window and starts reacting to events. |
| tk.Entry, tk.Button, tk.Listbox, tk.Label | A text box, a button, a list and a piece of text. |
| widget.grid(row=, column=, sticky=) | Places a widget in a grid of rows and columns. |
| columnconfigure / rowconfigure(weight=1) | Lets a column or row grow with the window. |
| entry.get() / entry.delete(0, "end") | Reads and clears a text box. |
| listbox.insert("end", text) / delete(0, "end") | Adds to and empties a list. |
| widget.bind("<Return>", function) | Runs a function when an event happens. |
| messagebox.showerror / showinfo / showwarning | Shows a pop-up message. |
| tk.StringVar, textvariable= | A value that a label displays automatically. |
| root.after(ms, function) | Runs a function later, from the main thread. |
| queue.Queue, put, get_nowait | Passes results safely from a thread to the main thread. |

## Next

Project 10 swaps Tkinter for pygame and puts everything together in a game with a loop that runs many times a second.

## Explore further

- Double-click a file in the list to open it with the program your computer normally uses.
- Show a second list with the files each known peer is sharing.
- Add a progress bar (ttk.Progressbar) for long downloads.
- Use ttk widgets for a more modern look.
- Let the user add a new peer's URL from the window.
