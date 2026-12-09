import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError

Path("index.html").write_text("<html><head><title>Tea Shop</title></head><body>Open daily</body></html>")

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = HTTPServer(("127.0.0.1", 0), QuietHandler)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()

with urlopen(f"http://127.0.0.1:{port}/index.html", timeout=5) as response:
    html = response.read().decode("utf-8")
    print(response.status, response.headers["Content-Type"])
start = html.find("<title>") + len("<title>")
print("title:", html[start:html.find("</title>")])

for path in ["/missing.html"]:
    try:
        urlopen(f"http://127.0.0.1:{port}{path}", timeout=5)
    except HTTPError as error:
        print("HTTPError", error.code, "for", path)
server.shutdown()