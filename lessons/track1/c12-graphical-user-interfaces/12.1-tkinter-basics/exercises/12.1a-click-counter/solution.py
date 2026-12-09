import tkinter as tk

window = tk.Tk()
window.title("Click counter")

count = tk.IntVar(value=0)            # a number the label can watch


def add_one():
    count.set(count.get() + 1)        # the label updates automatically


tk.Label(window, textvariable=count, font=("Helvetica", 32)).pack(padx=40, pady=10)
tk.Button(window, text="Click me", command=add_one).pack(pady=(0, 10))

window.mainloop()