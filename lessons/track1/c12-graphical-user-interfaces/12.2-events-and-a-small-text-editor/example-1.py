import tkinter as tk
from pathlib import Path

def load_file(path):
    return Path(path).read_text(encoding="utf-8") if Path(path).exists() else ""

def save_file(path, text):
    Path(path).write_text(text, encoding="utf-8")

def on_open(event=None):
    editor.delete("1.0", "end")
    editor.insert("1.0", load_file(name.get()))
    status.config(text=f"Opened {name.get()}")

def on_save(event=None):
    save_file(name.get(), editor.get("1.0", "end-1c"))
    status.config(text=f"Saved {name.get()}")

window = tk.Tk()
window.title("Mini editor")
top = tk.Frame(window)
top.pack(fill="x")
name = tk.Entry(top)
name.insert(0, "notes.txt")
name.pack(side="left", fill="x", expand=True)
tk.Button(top, text="Open", command=on_open).pack(side="left")
tk.Button(top, text="Save", command=on_save).pack(side="left")
editor = tk.Text(window, wrap="word", height=15)
editor.pack(fill="both", expand=True)
status = tk.Label(window, anchor="w")
status.pack(fill="x")

window.bind("<Control-s>", on_save)
window.bind("<Control-o>", on_open)
window.mainloop()