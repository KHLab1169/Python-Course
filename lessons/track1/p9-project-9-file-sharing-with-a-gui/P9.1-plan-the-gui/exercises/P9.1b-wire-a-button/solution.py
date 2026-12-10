import tkinter as tk

root = tk.Tk()
root.title("File sharing")

tk.Label(root, text="File name:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
query = tk.Entry(root, width=30)
query.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

files = tk.Listbox(root, height=10)
files.grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")

def add_file():
    """Copy the text from the box into the list, then clear the box."""
    name = query.get().strip()
    if name:                          # ignore empty or blank text
        files.insert("end", name)     # "end" means after the last item
        query.delete(0, "end")        # remove everything from position 0 to the end

fetch_button = tk.Button(root, text="Fetch", command=add_file)
fetch_button.grid(row=0, column=2, padx=5, pady=5)
query.bind("<Return>", lambda event: add_file())   # pressing Enter works too

root.columnconfigure(1, weight=1)
root.rowconfigure(1, weight=1)
root.mainloop()
