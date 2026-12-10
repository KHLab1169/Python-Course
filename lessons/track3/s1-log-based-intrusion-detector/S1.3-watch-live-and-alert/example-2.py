import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import requests

received = []

class Hook(BaseHTTPRequestHandler):
    def do_POST(self):
        received.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
        self.send_response(204)
        self.end_headers()
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), Hook)
threading.Thread(target=server.serve_forever, daemon=True).start()

def send_alert(url, rule, ip, detail):
    payload = {"text": f"[intrusion-watch] {rule} from {ip}: {detail}"}
    print("console:", payload["text"])
    try:
        requests.post(url, json=payload, timeout=3).raise_for_status()
    except requests.RequestException as error:
        print("  webhook failed, detector keeps running:", type(error).__name__)

send_alert(f"http://127.0.0.1:{server.server_address[1]}/hook", "brute-force", "203.0.113.9", "6 failures in 60s")
send_alert("http://127.0.0.1:9/hook", "user-enum", "198.51.100.4", "5 usernames in 300s")
print("webhook received:", received)
server.shutdown()