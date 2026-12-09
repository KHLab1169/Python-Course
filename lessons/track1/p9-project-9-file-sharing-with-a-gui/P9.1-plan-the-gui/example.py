import tkinter as tk

root = tk.Tk()
root.title("Greeter")

name = tk.Entry(root, width=20)              # a one-line text box
name.pack(padx=10, pady=5)

message = tk.Label(root, text="Type your name and press the button")
message.pack(padx=10, pady=5)

def greet():
    # Runs every time the button is clicked.
    message.config(text=f"Hello, {name.get() or 'stranger'}!")

tk.Button(root, text="Greet", command=greet).pack(pady=5)
root.mainloop()                              # show the window and wait for clicks
