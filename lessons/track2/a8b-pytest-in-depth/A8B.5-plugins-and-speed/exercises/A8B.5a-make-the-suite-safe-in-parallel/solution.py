# --- export.py ---
import csv
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer


def export_csv(rows, path):
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows(rows)


class InvoiceNumbers:
    def __init__(self, start=1):
        self.last = start - 1

    def next(self):
        self.last += 1
        return self.last


def serve_report(text, port=0):
    body = text.encode()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server

# --- test_export.py ---
import csv
from urllib.request import urlopen

import pytest

from export import InvoiceNumbers, export_csv, serve_report


@pytest.fixture
def numbers():
    return InvoiceNumbers()


@pytest.fixture
def server():
    started = []

    def start(text):
        s = serve_report(text, port=0)
        started.append(s)
        return f"http://127.0.0.1:{s.server_address[1]}/"

    yield start
    for s in started:
        s.shutdown()
        s.server_close()


def test_export_writes_rows(tmp_path):
    path = tmp_path / "export.csv"
    export_csv([["tea", 3], ["cake", 1]], path)
    assert list(csv.reader(path.open())) == [["tea", "3"], ["cake", "1"]]


def test_export_empty(tmp_path):
    path = tmp_path / "export.csv"
    export_csv([], path)
    assert path.read_text() == ""


def test_numbers_start_at_one(numbers):
    assert [numbers.next(), numbers.next()] == [1, 2]


def test_numbers_can_start_elsewhere():
    numbers = InvoiceNumbers(start=100)
    assert numbers.next() == 100


def test_report_is_served(server):
    assert urlopen(server("hello")).read() == b"hello"


def test_two_reports_at_once(server):
    a, b = server("one"), server("two")
    assert urlopen(a).read() == b"one" and urlopen(b).read() == b"two"
