"""Hidden tests for exercise 14.3a, "Threaded echo".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Each line comes back', setup='import socketserver\nclass Server:\n    """Remembers the handler instead of opening a port."""\n    made, allow_reuse_address, daemon_threads = [], False, False\n    def __init__(self, server_address, RequestHandlerClass, bind_and_activate=True):\n        self.server_address, self.RequestHandlerClass = server_address, RequestHandlerClass\n        Server.made.append(self)\n    def serve_forever(self, *args, **options):\n        pass\n    shutdown = server_close = server_bind = server_activate = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nundo.append(lambda names={n: getattr(socketserver, n) for n in ("ThreadingTCPServer", "TCPServer")}: vars(socketserver).update(names))\nsocketserver.ThreadingTCPServer = Server\nsocketserver.TCPServer = type("TCPServer", (Server,), {"__init__": lambda self, address, handler, *rest: None})\n', static=True)
def test_each_line_comes_back():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+\.py)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2])) or {"program.py": code}
    for file, text in files.items():
        pathlib.Path(file).write_text(text, encoding="utf-8")
    def start(word):
        """Run the learner's server: whichever of their files uses this."""
        found = [text for text in files.values() if re.search(word, text)]
        assert found, "No file uses " + re.findall(r"\w+", word)[-1] + ": start the server with it"
        rerun(source=found[-1])

    start("ThreadingTCPServer")
    import io, socketserver
    assert socketserver.ThreadingTCPServer.made, "The program never created a ThreadingTCPServer"
    server = socketserver.ThreadingTCPServer.made[-1]
    class Connection:
        """A client that has already typed its lines and then hangs up."""
        def __init__(self, typed):
            self.incoming, self.sent = io.BytesIO(typed), b""
        def makefile(self, mode="r", *args, **options):
            return self.incoming if "b" in mode else io.TextIOWrapper(self.incoming, encoding="utf-8")
        def recv(self, size, *flags):
            return self.incoming.read1(size)
        def sendall(self, data, *flags):
            self.sent += bytes(data)
        def send(self, data, *flags):
            self.sent += bytes(data)
            return len(data)
        def settimeout(self, *args):
            pass
        setsockopt = shutdown = settimeout
        def close(self):
            pass
    def client(typed):
        connection = Connection(typed)
        server.RequestHandlerClass(connection, ("127.0.0.1", 50000), server)
        return connection.sent

    got = client(b"hello\ntwo words\n")
    assert got.splitlines() == [b"hello", b"two words"], f"A client that sent 'hello' and 'two words' got {got!r} back"


@case('Every client gets its own echo', setup='import socketserver\nclass Server:\n    """Remembers the handler instead of opening a port."""\n    made, allow_reuse_address, daemon_threads = [], False, False\n    def __init__(self, server_address, RequestHandlerClass, bind_and_activate=True):\n        self.server_address, self.RequestHandlerClass = server_address, RequestHandlerClass\n        Server.made.append(self)\n    def serve_forever(self, *args, **options):\n        pass\n    shutdown = server_close = server_bind = server_activate = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nundo.append(lambda names={n: getattr(socketserver, n) for n in ("ThreadingTCPServer", "TCPServer")}: vars(socketserver).update(names))\nsocketserver.ThreadingTCPServer = Server\nsocketserver.TCPServer = type("TCPServer", (Server,), {"__init__": lambda self, address, handler, *rest: None})\n', static=True)
def test_every_client_gets_its_own_echo():
    import pathlib, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+\.py)\s*-{2,}\s*$", code)
    files = dict(zip(parts[1::2], parts[2::2])) or {"program.py": code}
    for file, text in files.items():
        pathlib.Path(file).write_text(text, encoding="utf-8")
    def start(word):
        """Run the learner's server: whichever of their files uses this."""
        found = [text for text in files.values() if re.search(word, text)]
        assert found, "No file uses " + re.findall(r"\w+", word)[-1] + ": start the server with it"
        rerun(source=found[-1])

    start("ThreadingTCPServer")
    import io, socketserver
    assert socketserver.ThreadingTCPServer.made, "The program never created a ThreadingTCPServer"
    server = socketserver.ThreadingTCPServer.made[-1]
    class Connection:
        """A client that has already typed its lines and then hangs up."""
        def __init__(self, typed):
            self.incoming, self.sent = io.BytesIO(typed), b""
        def makefile(self, mode="r", *args, **options):
            return self.incoming if "b" in mode else io.TextIOWrapper(self.incoming, encoding="utf-8")
        def recv(self, size, *flags):
            return self.incoming.read1(size)
        def sendall(self, data, *flags):
            self.sent += bytes(data)
        def send(self, data, *flags):
            self.sent += bytes(data)
            return len(data)
        def settimeout(self, *args):
            pass
        setsockopt = shutdown = settimeout
        def close(self):
            pass
    def client(typed):
        connection = Connection(typed)
        server.RequestHandlerClass(connection, ("127.0.0.1", 50000), server)
        return connection.sent

    first, second = client(b"from Ana\n"), client(b"from Ben\n")
    assert first.strip() == b"from Ana" and second.strip() == b"from Ben", f"Two clients got {first!r} and {second!r}"
