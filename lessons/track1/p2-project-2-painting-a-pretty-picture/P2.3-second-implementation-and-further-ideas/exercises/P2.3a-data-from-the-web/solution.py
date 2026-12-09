import os
import sys
from urllib.error import URLError
from urllib.request import urlopen

DEFAULT_URL = "https://example.com/data/temps.csv"   # put your real data URL here


def fetch_csv(url, cache_path="data_cache.csv"):
    """Download url into cache_path. Fall back to the old copy if offline."""
    try:
        with urlopen(url, timeout=10) as response:
            data = response.read()
        with open(cache_path, "wb") as f:
            f.write(data)
        print(f"Downloaded {len(data)} bytes")
    except (URLError, TimeoutError) as error:
        if not os.path.exists(cache_path):
            sys.exit(f"Could not download {url} ({error}) and no saved copy exists.")
        print(f"Download failed ({error}); using saved copy {cache_path}")
    return cache_path


if __name__ == "__main__":
    # Demo with a tiny local web server so it runs anywhere
    import threading
    from functools import partial
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

    with open("temps.csv", "w") as f:
        f.write("2026-10-01,14.5\n2026-10-02,13.0\n")
    # partial makes a new callable: SimpleHTTPRequestHandler with directory="." already filled in
    handler = partial(SimpleHTTPRequestHandler, directory=".")
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    good = f"http://127.0.0.1:{server.server_address[1]}/temps.csv"

    print(open(fetch_csv(good)).read().strip())
    server.shutdown()
    server.server_close()
    fetch_csv("http://127.0.0.1:9/temps.csv")       # nothing listens here
