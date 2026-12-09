import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import requests

ITEMS = [f"order-{i}" for i in range(1, 12)]

class Paged(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        start = int(q.get("cursor", ["0"])[0])
        page = ITEMS[start:start + 4]
        nxt = start + 4 if start + 4 < len(ITEMS) else None
        body = {"items": page, "next": f"/orders?cursor={nxt}" if nxt is not None else None}
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), Paged)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_address[1]}"

def all_orders(session, path="/orders"):
    pages = 0
    while path:
        data = session.get(base + path, timeout=2).json()
        pages += 1
        yield from data["items"]
        path = data["next"]
    print(f"  ({pages} pages fetched)")

with requests.Session() as s:
    orders = list(all_orders(s))
print(len(orders), orders[:3], orders[-1])
server.shutdown()