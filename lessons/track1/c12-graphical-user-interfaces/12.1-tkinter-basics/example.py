import tkinter as tk


def say_hello():
    name = name_entry.get()                      # read what was typed
    message.config(text=f"Hello, {name}!")       # change the label's text


window = tk.Tk()
window.title("Greeter")

tk.Label(window, text="Your name:").grid(row=0, column=0, padx=5, pady=5)
name_entry = tk.Entry(window)
name_entry.grid(row=0, column=1, padx=5)

tk.Button(window, text="Greet", command=say_hello).grid(row=1, column=0, columnspan=2)
message = tk.Label(window, text="")
message.grid(row=2, column=0, columnspan=2, pady=5)

window.mainloop()                                # wait for clicks until closed