# Run: python watch.py (it starts server.py itself)
# --- server.py ---
import json
import signal
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

WARM_UP, DRAIN = 1.0, 1.0
started = time.monotonic()
draining = threading.Event()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            self.reply(200, {"status": "alive"})
        elif self.path == "/readyz":
            ready = time.monotonic() - started >= WARM_UP and not draining.is_set()
            self.reply(200 if ready else 503, {"ready": ready})
        else:
            self.reply(404, {"error": "not found"})

    def reply(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    daemon_threads = False  # the default, True, would cut off requests still running when we exit


server = Server(("127.0.0.1", int(sys.argv[1])), Handler)


def on_sigterm(signum, frame):
    draining.set()  # not ready from now on: the Service stops sending new requests

    def finish():
        time.sleep(DRAIN)  # keep answering while the endpoints update
        server.shutdown()  # then stop taking new requests

    threading.Thread(target=finish).start()


signal.signal(signal.SIGTERM, on_sigterm)
server.serve_forever()
server.server_close()  # waits for the requests in flight to finish
print("server: drained and stopped", flush=True)
# --- watch.py ---
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

sys.stdout.reconfigure(line_buffering=True)  # print each line at once, in order with the server's

with socket.socket() as s:
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]

app = subprocess.Popen([sys.executable, "server.py", str(port)])


def probe(path):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=1) as r:
            return r.status
    except urllib.error.HTTPError as error:
        return error.code
    except OSError:
        return "no answer"


seen = None
sent_at = None
start = time.monotonic()
while app.poll() is None and time.monotonic() - start < 10:
    state = (probe("/healthz"), probe("/readyz"))
    if state != seen:
        print(f"healthz={state[0]} readyz={state[1]}")
        seen = state
    if state == (200, 200) and sent_at is None:
        time.sleep(0.3)
        print("-- SIGTERM --")
        app.send_signal(signal.SIGTERM)
        sent_at = time.monotonic()
    time.sleep(0.05)
print("exit code:", app.wait())
