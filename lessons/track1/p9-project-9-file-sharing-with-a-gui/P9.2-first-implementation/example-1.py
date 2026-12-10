import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
from xmlrpc.client import Fault

from peer import Node, start_server        # the peer from project 8

FOLDER = Path("shared")
node = Node(FOLDER)
threading.Thread(target=start_server, args=(node,), daemon=True).start()

root = tk.Tk()
root.title("File sharing")
query = tk.Entry(root, width=30)
query.pack(padx=8, pady=4)
files = tk.Listbox(root, width=40, height=10)
files.pack(padx=8, pady=4)

def refresh():
    files.delete(0, "end")
    for path in sorted(FOLDER.iterdir()):
        files.insert("end", path.name)

def on_fetch(event=None):
    name = query.get().strip()
    if not name:
        return
    try:
        node.fetch(name)
    except (Fault, OSError) as error:
        messagebox.showerror("Could not fetch", str(error))
        return
    query.delete(0, "end")
    refresh()

query.bind("<Return>", on_fetch)
tk.Button(root, text="Fetch", command=on_fetch).pack(pady=4)
refresh()
root.mainloop()