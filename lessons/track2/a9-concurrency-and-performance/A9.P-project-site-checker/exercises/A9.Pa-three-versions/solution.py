# --- sitecheck.py ---
# Needs: pip install requests httpx
"""Check a list of URLs three ways: sequentially, with threads, and with asyncio.

Each checker returns a list of (url, outcome, seconds) in input order, where outcome
is an HTTP status code as a string, "timeout" or "error".
"""
import asyncio
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import httpx
import requests

TIMEOUT = 1.0


def check_one(url, session=None):
    start = time.perf_counter()
    try:
        response = (session or requests).get(url, timeout=TIMEOUT)
        outcome = str(response.status_code)
    except requests.Timeout:
        outcome = "timeout"
    except requests.RequestException:
        outcome = "error"
    return url, outcome, time.perf_counter() - start


def check_sequential(urls):
    with requests.Session() as session:  # reuses connections between calls
        return [check_one(url, session) for url in urls]


def check_threads(urls, workers=20):
    # One plain requests.get per call: a shared Session is not guaranteed thread-safe.
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(check_one, urls))


async def _check_async_one(client, sem, url):
    async with sem:
        start = time.perf_counter()
        try:
            response = await client.get(url, timeout=TIMEOUT)
            outcome = str(response.status_code)
        except httpx.TimeoutException:
            outcome = "timeout"
        except httpx.HTTPError:
            outcome = "error"
        return url, outcome, time.perf_counter() - start


async def _check_async(urls, limit):
    sem = asyncio.Semaphore(limit)
    async with httpx.AsyncClient() as client:
        return await asyncio.gather(*(_check_async_one(client, sem, u) for u in urls))


def check_async(urls, limit=20):
    return asyncio.run(_check_async(urls, limit))


# ---- a local server for offline testing ----
# /ok/<ms> waits <ms> then returns 200, /status/<code> returns that code,
# /hang waits longer than TIMEOUT.
class _Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        kind, _, arg = self.path.strip("/").partition("/")
        try:
            time.sleep(3 if kind == "hang" else (int(arg) / 1000 if kind == "ok" else 0))
            self.send_response(int(arg) if kind == "status" else 200)
            self.end_headers()
        except (BrokenPipeError, ConnectionResetError):
            pass

    def log_message(self, *args):
        pass


class _Server(ThreadingHTTPServer):
    request_queue_size = 128  # the default backlog of 5 drops bursts of connections
    daemon_threads = True


def start_test_server():
    server = _Server(("127.0.0.1", 0), _Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}"


if __name__ == "__main__":
    base = start_test_server()
    urls = [f"{base}/ok/100", f"{base}/status/404", f"{base}/hang", "http://127.0.0.1:1/"]
    for checker in (check_sequential, check_threads, check_async):
        results = checker(urls)
        print(f"{checker.__name__:<17}", [outcome for _, outcome, _ in results])