# Click counter

A window with a label and a button. Each click increases the number shown on the label.

## Hints

- Create the window with tk.Tk(), then a Label and a Button, and call pack() on each so they appear.
- Keep the count in a tk.IntVar and give the label textvariable=count, so the label updates by itself.
- The button's command function reads count.get(), adds 1 and calls count.set(...). Remember window.mainloop() at the end.

## Explanation

An IntVar is a value Tkinter widgets can watch: when it changes, every widget using it redraws. The same could be done with a normal variable and label.config(text=...). A common mistake is command=add_one(), which calls the function once while building the window and gives the button its return value instead.
