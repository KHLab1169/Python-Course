import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch(name, seconds):
    time.sleep(seconds)                       # stands in for waiting on a server
    if name == "broken":
        raise ConnectionError(f"{name} did not answer")
    return f"{name}: ok"

jobs = {"weather": 0.3, "news": 0.2, "rates": 0.25, "broken": 0.1, "maps": 0.35}
start = time.perf_counter()
with ThreadPoolExecutor(max_workers=5) as pool:
    futures = {pool.submit(fetch, name, s): name for name, s in jobs.items()}
    for future in as_completed(futures):
        try:
            print(future.result())
        except ConnectionError as error:
            print("failed:", error)
elapsed = time.perf_counter() - start
print("about as long as the slowest job, not the sum:", elapsed < 0.6)