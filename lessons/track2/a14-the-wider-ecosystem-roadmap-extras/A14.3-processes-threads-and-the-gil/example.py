SWITCH_MS = 5          # CPython hands the GIL to another thread every 5 ms (sys.getswitchinterval())

def simulate(tasks, interpreters):
    """Run tasks in 1 ms steps. Each task is a list of ("cpu", ms) and ("io", ms) steps.
    Waiting (io) needs no lock. Computing (cpu) needs one of `interpreters` GILs."""
    tasks = [list(t) for t in tasks]
    ms = turn = 0
    while any(tasks):
        want = [i for i, t in enumerate(tasks) if t and t[0][0] == "cpu"]
        running = {want[(turn + k) % len(want)] for k in range(min(interpreters, len(want)))}
        for i, t in enumerate(tasks):
            if t and (t[0][0] == "io" or i in running):
                kind, left = t[0]
                t[0] = (kind, left - 1)
                if left == 1:
                    t.pop(0)
        ms += 1
        if ms % SWITCH_MS == 0:
            turn += 1
    return ms

jobs = {
    "waiting  ": [("io", 200)],                 # a network call
    "computing": [("cpu", 200)],                # pure-Python maths
    "mixed    ": [("cpu", 20), ("io", 180)],    # parse a request, then wait for the database
}
for name, job in jobs.items():
    one_by_one = sum(ms for _, ms in job) * 4
    threads = simulate([job] * 4, interpreters=1)      # 4 threads share one GIL
    processes = simulate([job] * 4, interpreters=4)    # 4 processes, a GIL each
    print(f"{name}: one by one {one_by_one} ms | 4 threads {threads} ms | 4 processes {processes} ms")
