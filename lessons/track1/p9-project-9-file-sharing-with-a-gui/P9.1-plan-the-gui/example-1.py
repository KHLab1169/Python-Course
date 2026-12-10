import tkinter as tk

root = tk.Tk()
root.title("File sharing")

tk.Label(root, text="File name:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
query = tk.Entry(root, width=30)
query.grid(row=0, column=1, padx=5)

files = tk.Listbox(root, width=45, height=8)
files.grid(row=1, column=0, columnspan=3, padx=5, pady=5)
status = tk.Label(root, text="Ready", anchor="w")
status.grid(row=2, column=0, columnspan=3, sticky="we", padx=5)

def on_fetch():
    name = query.get().strip()
    if name:
        files.insert("end", name)          # later: ask the peer for the file
        status.config(text=f"Fetched {name}")

tk.Button(root, text="Fetch", command=on_fetch).grid(row=0, column=2, padx=5)
root.mainloop()