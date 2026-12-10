import threading
import time

counter = 0
lock = threading.Lock()
N_THREADS, N_INCREMENTS = 4, 10_000


def unsafe():
    global counter
    for _ in range(N_INCREMENTS):
        value = counter       # read
        time.sleep(0)         # yield to other threads: widens the gap so the race shows every run
        counter = value + 1   # write: may overwrite increments other threads made meanwhile


def safe():
    global counter
    for _ in range(N_INCREMENTS):
        with lock:            # only one thread at a time runs the read-and-write
            counter += 1


def run(worker):
    global counter
    counter = 0
    threads = [threading.Thread(target=worker) for _ in range(N_THREADS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter


expected = N_THREADS * N_INCREMENTS
for attempt in range(3):
    print(f"unsafe run {attempt + 1}: {run(unsafe):>7} (expected {expected})")
print(f"with lock:    {run(safe):>7} (expected {expected})")
assert run(safe) == expected