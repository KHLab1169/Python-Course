import queue
import threading
import time
import tkinter as tk

root = tk.Tk()
root.title("Background work")
status = tk.StringVar(value="Ready")           # a Label can follow this value
results = queue.Queue()                        # threads leave their results here

def slow_job():
    time.sleep(2)                              # pretend this is a slow download
    results.put("Finished!")                   # never touch widgets from a thread

def start():
    status.set("Working...")
    threading.Thread(target=slow_job, daemon=True).start()

def check_results():
    try:
        status.set(results.get_nowait())       # only the main thread updates widgets
    except queue.Empty:
        pass
    root.after(100, check_results)             # look again in 100 milliseconds

tk.Button(root, text="Start", command=start).pack(padx=20, pady=5)
tk.Label(root, textvariable=status).pack(padx=20, pady=5)
check_results()
root.mainloop()
