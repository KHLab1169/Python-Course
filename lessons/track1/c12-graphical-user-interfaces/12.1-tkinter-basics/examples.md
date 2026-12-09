# Examples for 12.1

## Worked example: A greeter window

Notice command=say_hello without brackets: you hand the function to the button, and Tkinter calls it on each click. Tkinter comes with Python on Windows and macOS. On some Linux systems you install it separately, for example with sudo apt install python3-tk.

## Example 1: A tip calculator window

This needs a screen, so run it on your own computer. `grid` lays the form out as a small table. The button calls `on_calculate`, which reads the Entry and updates the Label, while the arithmetic lives in `tip_text`, a plain function.

## Example 2: Testing the logic without a window

Because the calculation does not touch any widget, you can check it in a normal script or test, including on a computer with no screen. The GUI then only connects buttons to these functions.
