import time
from concurrent.futures import ThreadPoolExecutor


def io_task(_):
    time.sleep(0.05)  # waiting: the GIL is released


def cpu_task(_):
    return sum(i * i for i in range(200_000))  # computing: the GIL is held


def measure(task, label):
    start = time.perf_counter()
    for i in range(8):
        task(i)
    seq = time.perf_counter() - start
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(task, range(8)))
    threaded = time.perf_counter() - start
    print(f"{label}: sequential {seq:.2f} s, 8 threads {threaded:.2f} s")


measure(io_task, "I/O-bound")
measure(cpu_task, "CPU-bound")