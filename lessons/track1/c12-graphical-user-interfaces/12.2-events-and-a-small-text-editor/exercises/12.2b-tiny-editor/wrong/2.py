import tkinter as tk
from tkinter import messagebox


def build_editor():
    window = tk.Tk()
    window.title("Tiny editor")
    top = tk.Frame(window)
    top.pack(fill="x")
    filename = tk.Entry(top)
    filename.pack(side="left", fill="x", expand=True, padx=5, pady=5)
    text = tk.Text(window, width=60, height=20, wrap="word")
    text.pack(fill="both", expand=True, padx=5, pady=(0, 5))

    def on_load():
        try:
            with open(filename.get(), encoding="utf-8") as f:
                content = f.read()
        except OSError as error:
            messagebox.showerror("Could not open file", str(error))
            return
        text.delete("1.0", "end")
        text.insert("1.0", content)

    def on_save():
        with open("notes.txt", "w", encoding="utf-8") as f:
            f.write(text.get("1.0", "end-1c"))

    tk.Button(top, text="Load", command=on_load).pack(side="left")
    tk.Button(top, text="Save", command=on_save).pack(side="left", padx=5)
    return window


if __name__ == "__main__":
    build_editor().mainloop()
