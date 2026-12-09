import threading
import time


def download(name, seconds, results):
    time.sleep(seconds)  # stands in for waiting on the network
    results[name] = f"{name} done"


results = {}
threads = [
    threading.Thread(target=download, args=(f"file{i}", 0.3, results)) for i in range(5)
]

start = time.perf_counter()
for t in threads:
    t.start()
for t in threads:
    t.join()  # wait for every thread to finish
elapsed = time.perf_counter() - start

print(sorted(results))
print(f"5 downloads of 0.3 s each took {elapsed:.2f} s")