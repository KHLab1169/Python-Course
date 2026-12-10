import tkinter as tk

root = tk.Tk()
root.title("File sharing")

# Row 0: a label, the text box and the button side by side.
tk.Label(root, text="File name:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
query = tk.Entry(root, width=30)
query.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
fetch_button = tk.Button(root, text="Fetch")
fetch_button.grid(row=0, column=2, padx=5, pady=5)

# Row 1: the list of files, spanning all three columns.
files = tk.Listbox(root, height=10)
files.grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")

# When the window is resized, let the text box and the list grow.
root.columnconfigure(1, weight=1)
root.rowconfigure(1, weight=1)

root.mainloop()
