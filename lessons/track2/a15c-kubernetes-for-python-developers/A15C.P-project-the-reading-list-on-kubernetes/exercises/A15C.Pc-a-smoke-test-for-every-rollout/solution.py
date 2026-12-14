# --- smoke.py ---
import http.cookiejar
import json
import re
import secrets
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

TIMEOUT = 5


class Smoke:
    def __init__(self, base_url):
        self.base = base_url.rstrip("/")
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))

    def get(self, path):
        with self.opener.open(self.base + path, timeout=TIMEOUT) as r:
            return r.status, r.read().decode()

    def post(self, path, form_page, fields):
        match = re.search(r'name="csrf_token" value="([^"]+)"', form_page)
        data = dict(fields, **({"csrf_token": match.group(1)} if match else {}))
        body = urllib.parse.urlencode(data).encode()
        with self.opener.open(self.base + path, data=body, timeout=TIMEOUT) as r:
            return r.status, r.read().decode()

    def wait_for_health(self, deadline_seconds):
        end = time.monotonic() + deadline_seconds
        while True:
            try:
                status, body = self.get("/health")
                if status == 200 and json.loads(body).get("status") == "ok":
                    return True
            except (OSError, ValueError):
                pass
            if time.monotonic() >= end:
                return False
            time.sleep(min(1, deadline_seconds / 10))


def run(base_url, deadline_seconds=60):
    smoke = Smoke(base_url)
    if not smoke.wait_for_health(deadline_seconds):
        print(f"FAIL health: no ok from /health within {deadline_seconds} s")
        return 1
    print("ok   health")
    try:
        status, login_page = smoke.get("/login")
        assert status == 200, f"/login answered {status}"
        print("ok   login page")
        _, register_page = smoke.get("/register")
        name = "smoke" + secrets.token_hex(4)
        smoke.post("/register", register_page, {"username": name, "password": secrets.token_hex(16)})
        _, home = smoke.get("/")
        title = "Smoke test " + secrets.token_hex(3)
        _, home = smoke.post("/books", home, {"title": title, "author": "Smoke", "status": "to-read", "rating": ""})
        assert title in home, "the new book isn't on the list page"
        print("ok   register and add a book")
    except (AssertionError, OSError) as error:
        print(f"FAIL {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1]))
# --- test_smoke.py ---
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

import smoke


def fake_app(healthy=True, keeps_books=True):
    books = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/health":
                self.reply('{"status": "ok"}' if healthy else '{"status": "starting"}')
            elif self.path in ("/login", "/register"):
                self.reply('<form><input type="hidden" name="csrf_token" value="tok"></form>')
            elif self.path == "/":
                items = "".join(f"<li>{b}</li>" for b in books)
                self.reply(f'<ul>{items}</ul><form><input type="hidden" name="csrf_token" value="tok"></form>')
            else:
                self.send_error(404)

        def do_POST(self):
            length = int(self.headers["Content-Length"])
            form = urllib.parse.parse_qs(self.rfile.read(length).decode())
            if form.get("csrf_token") != ["tok"]:
                self.send_error(400)
                return
            if self.path == "/books" and keeps_books:
                books.append(form["title"][0])
            self.send_response(302)
            self.send_header("Location", "/")
            self.end_headers()

        def reply(self, text):
            data = text.encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


@pytest.fixture
def serve():
    servers = []

    def start(**kwargs):
        server = fake_app(**kwargs)
        servers.append(server)
        return f"http://127.0.0.1:{server.server_address[1]}"

    yield start
    for server in servers:
        server.shutdown()


def test_a_working_app_passes(serve, capsys):
    assert smoke.run(serve(), deadline_seconds=2) == 0
    assert capsys.readouterr().out.splitlines() == ["ok   health", "ok   login page", "ok   register and add a book"]


def test_an_app_that_never_gets_healthy_fails_in_time(serve, capsys):
    assert smoke.run(serve(healthy=False), deadline_seconds=0.5) == 1
    assert "FAIL health" in capsys.readouterr().out


def test_a_book_that_never_appears_fails(serve, capsys):
    assert smoke.run(serve(keeps_books=False), deadline_seconds=2) == 1
    assert "isn't on the list page" in capsys.readouterr().out


def test_nothing_listening_fails(capsys):
    assert smoke.run("http://127.0.0.1:9", deadline_seconds=0.3) == 1
