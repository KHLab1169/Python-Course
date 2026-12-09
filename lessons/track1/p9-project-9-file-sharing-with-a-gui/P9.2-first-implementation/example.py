import tkinter as tk
from pathlib import Path

root = tk.Tk()
root.title("Folder viewer")
folder = Path.home()

listing = tk.Listbox(root, width=40, height=12)
listing.pack(padx=10, pady=5, fill="both", expand=True)

def refresh():
    listing.delete(0, "end")                 # empty the list first
    for path in sorted(folder.iterdir()):
        if path.is_file():
            listing.insert("end", path.name)

tk.Button(root, text="Refresh", command=refresh).pack(pady=5)
refresh()                                    # fill it once at the start
root.mainloop()
