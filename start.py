#!/usr/bin/env python3
"""Start the Python Course on this computer.

Serves this folder at http://127.0.0.1:8765 and opens it in your browser.
Keep this window open while you study; close it (or press Ctrl+C) to stop.
Started from the app menu, it runs without a window: use "Stop the course" there, or
python3 start.py --stop.

Your progress is also saved in my-progress.json in this folder (see courseapp.py).

The port stays the same every time on purpose: your browser keeps your
progress per address, so a different port would look like a fresh start.
"""

import http.server
import os
import sys
import threading
import webbrowser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import courseapp  # noqa: E402

PORT = 8765
HERE = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".wasm": "application/wasm",
        ".js": "text/javascript",
        ".mjs": "text/javascript",
        ".json": "application/json",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=HERE, **kwargs)

    def log_message(self, *args):  # keep the window quiet
        pass

    # The few JSON endpoints the page uses; every other GET serves a file from this folder.
    ROUTES = {
        ("GET", "/api/progress"): lambda h: courseapp.progress_get(h, HERE),
        ("POST", "/api/progress"): lambda h: courseapp.progress_post(h, HERE, PORT),
        ("GET", "/api/ta"): lambda h: courseapp.ta_get(h),
        ("POST", "/api/ta"): lambda h: courseapp.ta_post(h, PORT),
    }

    def route(self, method):
        fn = self.ROUTES.get((method, self.path.split("?")[0]))
        if fn:
            courseapp.serve(self, lambda: fn(self))
        return fn is not None

    def do_GET(self):
        if not self.route("GET"):
            super().do_GET()

    def do_POST(self):
        if not self.route("POST"):
            courseapp.send_json(self, 404, {"error": "not found"})


def main():
    if "--stop" in sys.argv:
        courseapp.stop(HERE, "The Python Course")
    url = f"http://127.0.0.1:{PORT}/"
    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    except OSError:
        print(f"Port {PORT} is busy. The course may already be running: {url}")
        webbrowser.open(url)
        sys.exit(0)
    courseapp.write_pid(HERE)
    print(f"Python Course is running at {url}")
    print("Leave this window open while you study. Press Ctrl+C to stop.")
    if "--no-browser" not in sys.argv:  # the automatic checks start it without a browser
        threading.Timer(0.8, webbrowser.open, args=(url,)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        courseapp.clear_pid(HERE)


if __name__ == "__main__":
    main()
