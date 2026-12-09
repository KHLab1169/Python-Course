import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import requests

calls = {"n": 0}

class Flaky(BaseHTTPRequestHandler):
    def do_GET(self):
        calls["n"] += 1
        if self.path.startswith("/rates") and calls["n"] < 3:
            self.send_response(503)                      # fails twice, then works
            self.end_headers()
            return
        status, body = (200, {"CAD": 1.0, "USD": 0.71}) if self.path.startswith("/rates") else (404, {"error": "not found"})
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), Flaky)
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{server.server_address[1]}"

RETRYABLE = {429, 502, 503, 504}

def get_json(session, path, attempts=4, delay=0.05):
    for attempt in range(1, attempts + 1):
        try:
            r = session.get(BASE + path, timeout=2)
        except requests.ConnectionError:
            r = None
        if r is not None and r.status_code not in RETRYABLE:
            r.raise_for_status()                         # 4xx: do not retry
            return r.json()
        print(f"  attempt {attempt}: {r.status_code if r is not None else 'no connection'}, waiting {delay:.2f}s")
        time.sleep(delay)
        delay *= 2
    raise RuntimeError(f"{path} still failing after {attempts} attempts")

with requests.Session() as s:
    print(get_json(s, "/rates"))
    try:
        get_json(s, "/nope")
    except requests.HTTPError as error:
        print("HTTPError:", error.response.status_code, error.response.json())
server.shutdown()