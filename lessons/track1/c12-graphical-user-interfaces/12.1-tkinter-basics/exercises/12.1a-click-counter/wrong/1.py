import tkinter as tk

window = tk.Tk()
window.title("Click counter")

count = 0

def add_one():
    global count
    count += 1                        # the number changes, but the label never hears about it

tk.Label(window, text=count, font=("Helvetica", 32)).pack(padx=40, pady=10)
tk.Button(window, text="Click me", command=add_one).pack(pady=(0, 10))

window.mainloop()
