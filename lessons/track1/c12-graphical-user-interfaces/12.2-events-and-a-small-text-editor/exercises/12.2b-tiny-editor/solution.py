import tkinter as tk
from tkinter import messagebox


def load_file(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def save_file(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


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
            content = load_file(filename.get())
        except OSError as error:
            messagebox.showerror("Could not open file", str(error))
            return
        text.delete("1.0", "end")
        text.insert("1.0", content)

    def on_save():
        try:
            save_file(filename.get(), text.get("1.0", "end-1c"))
        except OSError as error:
            messagebox.showerror("Could not save file", str(error))
            return
        window.title(f"Tiny editor - saved {filename.get()}")

    tk.Button(top, text="Load", command=on_load).pack(side="left")
    tk.Button(top, text="Save", command=on_save).pack(side="left", padx=5)
    return window


if __name__ == "__main__":
    # Check the file helpers without a window
    save_file("editor_test.txt", "line one\nline two")
    assert load_file("editor_test.txt") == "line one\nline two"
    build_editor().mainloop()