import tkinter as tk

window = tk.Tk()
window.title("Key echo")

label = tk.Label(window, text="Press any key", font=("Helvetica", 24), width=20)
label.pack(padx=20, pady=30)


def show_key(event):
    label.config(text=f"You pressed: {event.keysym}")


window.bind("<Key>", show_key)      # every key press in this window
window.mainloop()