import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import requests


class Handler(BaseHTTPRequestHandler):  # a tiny local API so the example runs offline
    def do_GET(self):
        found = self.path == "/users/1"
        body = {"id": 1, "name": "Ada"} if found else {"error": "not found"}
        self.send_response(200 if found else 404)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def log_message(self, *args):
        pass


server = HTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"

for path in ["/users/1", "/users/99"]:
    r = requests.get(base + path, timeout=5)  # always set a timeout
    print(r.status_code, r.ok, r.headers["Content-Type"], r.json())
server.shutdown()
