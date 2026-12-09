# Needs: pip install httpx
# A local test server stands in for the internet, so the demo runs offline.
# For real sites, replace URLS with your own list and drop start_test_server().
import asyncio
import random
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import httpx

MAX_CONCURRENT = 5
TIMEOUT = 1.0  # seconds per request


# ---- test server: /ok/<ms> answers after a delay, /hang never answers in time ----
in_flight = 0
peak = 0
lock = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        global in_flight, peak
        with lock:
            in_flight += 1
            peak = max(peak, in_flight)
        try:
            kind, _, arg = self.path.strip("/").partition("/")
            time.sleep(3 if kind == "hang" else int(arg) / 1000)
            status = int(arg) if kind == "status" else 200
            self.send_response(status)
            self.end_headers()
            self.wfile.write(b"hello")
        except (BrokenPipeError, ConnectionResetError):
            pass  # the client gave up (timeout)
        finally:
            with lock:
                in_flight -= 1

    def log_message(self, *args):
        pass  # keep the demo output quiet


class Server(ThreadingHTTPServer):
    request_queue_size = 128  # the default backlog of 5 drops bursts of connections
    daemon_threads = True


def start_test_server():
    server = Server(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}"


# ---- the fetcher ----
async def fetch(client, sem, url):
    async with sem:  # at most MAX_CONCURRENT requests are open at once
        try:
            response = await client.get(url, timeout=TIMEOUT)
            return url, str(response.status_code)
        except httpx.TimeoutException:
            return url, "timeout"
        except httpx.HTTPError as e:
            return url, f"error: {type(e).__name__}"


async def fetch_all(urls):
    sem = asyncio.Semaphore(MAX_CONCURRENT)
    async with httpx.AsyncClient() as client:  # one client reuses connections
        return await asyncio.gather(*(fetch(client, sem, u) for u in urls))


if __name__ == "__main__":
    base = start_test_server()
    random.seed(0)
    urls = [f"{base}/ok/{random.randint(50, 300)}" for _ in range(27)]
    urls += [f"{base}/hang", f"{base}/status/404", f"{base}/status/500"]

    start = time.perf_counter()
    results = asyncio.run(fetch_all(urls))
    elapsed = time.perf_counter() - start

    counts = {}
    for _, outcome in results:
        counts[outcome] = counts.get(outcome, 0) + 1
    print(f"{len(urls)} URLs in {elapsed:.2f} s")
    print("outcomes:", dict(sorted(counts.items())))
    print(f"peak concurrent requests seen by the server: {peak} (limit {MAX_CONCURRENT})")