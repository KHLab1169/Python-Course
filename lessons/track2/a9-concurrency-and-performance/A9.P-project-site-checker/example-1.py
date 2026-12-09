import asyncio
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class Slow(BaseHTTPRequestHandler):
    def do_GET(self):
        delay, status = {"/fast": (0.05, 200), "/slow": (0.3, 200), "/missing": (0.05, 404)}.get(self.path, (0.1, 200))
        time.sleep(delay)
        self.send_response(status)
        self.end_headers()
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), Slow)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_address[1]}"
urls = [base + p for p in ["/fast", "/slow", "/missing", "/a", "/b", "/c"]]

@dataclass(frozen=True)
class Result:
    url: str
    status: int

def check(url):
    try:
        with urllib.request.urlopen(url, timeout=2) as r:
            return Result(url, r.status)
    except urllib.error.HTTPError as e:
        return Result(url, e.code)

def sequential(urls):
    return [check(u) for u in urls]

def threaded(urls, workers=6):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(check, urls))

async def with_asyncio(urls, limit=6):
    sem = asyncio.Semaphore(limit)
    async def one(u):
        async with sem:
            return await asyncio.to_thread(check, u)   # an async HTTP client would go here
    return await asyncio.gather(*(one(u) for u in urls))

timings = {}
for name, run in [("sequential", lambda: sequential(urls)), ("threads", lambda: threaded(urls)),
                  ("asyncio", lambda: asyncio.run(with_asyncio(urls)))]:
    start = time.perf_counter()
    results = run()
    timings[name] = time.perf_counter() - start
    timings[name + "_results"] = results

print("all three agree:", timings["sequential_results"] == timings["threads_results"] == timings["asyncio_results"])
print([(r.url.rsplit("/", 1)[1], r.status) for r in timings["threads_results"]])
print("sequential is roughly the sum of the delays:", timings["sequential"] > 0.6)
print("threads and asyncio are roughly the slowest delay:", timings["threads"] < 0.5 and timings["asyncio"] < 0.5)
server.shutdown()