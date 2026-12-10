import queue
import threading
import time
import tkinter as tk

root = tk.Tk()
root.title("Responsive fetch")
status = tk.StringVar(value="Ready")
results = queue.Queue()

def worker(name):
    time.sleep(2)                                    # pretend the network is slow
    results.put(f"Fetched {name}")

def on_fetch():
    button.config(state="disabled")
    status.set("Fetching…")
    threading.Thread(target=worker, args=("recipe.txt",), daemon=True).start()

def check_queue():
    try:
        message = results.get_nowait()
    except queue.Empty:
        pass
    else:
        status.set(message)
        button.config(state="normal")
    root.after(100, check_queue)

button = tk.Button(root, text="Fetch", command=on_fetch)
button.pack(padx=20, pady=10)
tk.Label(root, textvariable=status).pack(pady=(0, 10))
check_queue()
root.mainloop()