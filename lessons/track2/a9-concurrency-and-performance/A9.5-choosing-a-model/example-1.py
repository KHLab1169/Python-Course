import time

def io_task():
    time.sleep(0.2)                            # waiting, not computing

def cpu_task():
    return sum(i * i for i in range(1_500_000))

def classify(fn):
    wall_start, cpu_start = time.perf_counter(), time.process_time()
    fn()
    wall = time.perf_counter() - wall_start
    cpu = time.process_time() - cpu_start
    busy = cpu / wall
    kind = "CPU-bound -> processes" if busy > 0.7 else "I/O-bound -> threads or asyncio"
    print(f"{fn.__name__:8} CPU busy {'over 70%' if busy > 0.7 else 'under 70%'} of the time: {kind}")

classify(io_task)
classify(cpu_task)