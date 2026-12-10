import queue
import threading
import time

results = queue.Queue()

def slow_fetch(name):
    time.sleep(0.2)                                  # asking peers takes a while
    results.put(f"fetched {name}")

def check_queue(log):
    try:
        while True:
            log.append(results.get_nowait())
    except queue.Empty:
        pass

log = []
threading.Thread(target=slow_fetch, args=("recipe.txt",), daemon=True).start()
ticks = 0
while not log:                                       # stands in for root.after(100, check_queue)
    ticks += 1
    check_queue(log)
    time.sleep(0.05)
print(log, "| the window stayed free for", "several" if ticks > 2 else "few", "ticks")