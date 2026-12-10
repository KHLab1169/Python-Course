import tkinter as tk


def on_click(event):                      # event describes what happened
    status.config(text=f"Clicked at x={event.x}, y={event.y}")


def on_enter(event):
    status.config(text=f"You typed: {entry.get()}")


window = tk.Tk()
window.title("Events")

canvas = tk.Canvas(window, width=300, height=150, bg="white")
canvas.pack()
canvas.bind("<Button-1>", on_click)       # left mouse button on the canvas

entry = tk.Entry(window)
entry.pack(fill="x")
entry.bind("<Return>", on_enter)          # Enter key while typing in the entry

status = tk.Label(window, text="Click the white area or press Enter")
status.pack()

window.mainloop()