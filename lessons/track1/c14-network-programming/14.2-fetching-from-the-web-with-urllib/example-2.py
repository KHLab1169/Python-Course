import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

Path("logo.bin").write_bytes(bytes(range(256)) * 40)

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = HTTPServer(("127.0.0.1", 0), QuietHandler)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()

def download(url, target):
    try:
        with urlopen(url, timeout=5) as response, open(target, "wb") as out:
            out.write(response.read())
    except HTTPError as error:
        return f"server said {error.code}"
    except URLError as error:
        return f"could not connect ({error.reason.__class__.__name__})"
    return f"saved {Path(target).stat().st_size:,} bytes"

print(download(f"http://127.0.0.1:{port}/logo.bin", "copy.bin"))
print(download(f"http://127.0.0.1:{port}/nope.bin", "nope.bin"))
server.shutdown()
server.server_close()                  # stop listening on the port
print(download(f"http://127.0.0.1:{port}/logo.bin", "late.bin"))