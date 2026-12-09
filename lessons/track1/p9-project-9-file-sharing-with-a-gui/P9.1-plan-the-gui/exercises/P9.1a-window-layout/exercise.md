# Window layout

Build the window with an entry, a button and a listbox, with no networking yet.

## Hints

- Create the window with tk.Tk(), then an Entry, a Button and a Listbox, all with root as their parent.
- grid places widgets in rows and columns. Put the label, entry and button in row 0, and the listbox in row 1 with columnspan=3.
- sticky="nsew" makes a widget fill its cell, and root.columnconfigure(1, weight=1) and root.rowconfigure(1, weight=1) let that column and row grow when the window is resized.

## Explanation

Planning the layout first, before any networking, keeps the two problems separate: you can see and resize the window without a peer running. grid suits forms like this because the entry, button and list line up in neat columns. A common mistake is mixing pack and grid in the same window: current Tkinter stops with a TclError, and older versions could hang.

## Checklist

- Build the window with an entry, a button and a listbox, with no networking yet
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
