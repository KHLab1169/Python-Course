"""Hidden tests for exercise P8.3b, "Safety".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Reading outside the folder', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared")\nfor path, text in [("shared/tea.txt", "Green tea"), ("secret.txt", "TOP SECRET")]:\n    with open(path, "w") as f:\n        f.write(text)\nclass Peer:\n    """Another peer on the network."""\n    def __init__(self, files):\n        self.files, self.histories = files, []\n    def hello(self, url):\n        return True\n    def query(self, name, history=()):\n        self.histories.append(list(history))\n        if name in self.files:\n            return Binary(self.files[name])\n        raise Fault(1, f"Could not find {name}")\nfor port, files in [(4243, {}), (4244, {"cake.txt": b"Carrot cake"})]:\n    Server(("localhost", port)).register_instance(Peer(files))\nServer.peers = {port: server.instance for port, server in Server.made.items()}\n')
def test_reading_outside_the_folder():
    import pathlib
    from xmlrpc.client import Fault
    from xmlrpc.server import SimpleXMLRPCServer
    assert "Node" in ns, "Define the class Node (the task names it)"
    peers = SimpleXMLRPCServer.peers
    node = Node("http://localhost:4242", "shared", "s3cret")
    def refused(call, *args):
        """The Fault this call raises, or None."""
        try:
            call(*args)
        except Fault as fault:
            return fault
    def content(answer):
        return bytes(getattr(answer, "data", answer))

    for name in ("../secret.txt", str(pathlib.Path("secret.txt").resolve())):
        assert refused(node.query, name, []), f"query({name!r}) reached a file outside the folder"
    pathlib.Path("shared2").mkdir()
    pathlib.Path("shared2/x.txt").write_text("x")
    assert refused(node.query, "../shared2/x.txt", []), "../shared2/x.txt is outside the folder too: use is_relative_to, not startswith"


@case('Writing outside the folder', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared")\nfor path, text in [("shared/tea.txt", "Green tea"), ("secret.txt", "TOP SECRET")]:\n    with open(path, "w") as f:\n        f.write(text)\nclass Peer:\n    """Another peer on the network."""\n    def __init__(self, files):\n        self.files, self.histories = files, []\n    def hello(self, url):\n        return True\n    def query(self, name, history=()):\n        self.histories.append(list(history))\n        if name in self.files:\n            return Binary(self.files[name])\n        raise Fault(1, f"Could not find {name}")\nfor port, files in [(4243, {}), (4244, {"cake.txt": b"Carrot cake"})]:\n    Server(("localhost", port)).register_instance(Peer(files))\nServer.peers = {port: server.instance for port, server in Server.made.items()}\n')
def test_writing_outside_the_folder():
    import pathlib
    from xmlrpc.client import Fault
    from xmlrpc.server import SimpleXMLRPCServer
    assert "Node" in ns, "Define the class Node (the task names it)"
    peers = SimpleXMLRPCServer.peers
    node = Node("http://localhost:4242", "shared", "s3cret")
    def refused(call, *args):
        """The Fault this call raises, or None."""
        try:
            call(*args)
        except Fault as fault:
            return fault
    def content(answer):
        return bytes(getattr(answer, "data", answer))

    peers[4244].files["../evil.txt"] = b"gotcha"
    node.hello("http://localhost:4244")
    assert refused(node.fetch, "../evil.txt", "s3cret"), "fetch('../evil.txt') should raise a Fault"
    assert not pathlib.Path("evil.txt").exists(), "fetch wrote a file outside the folder"


@case('A long way from home', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared")\nfor path, text in [("shared/tea.txt", "Green tea"), ("secret.txt", "TOP SECRET")]:\n    with open(path, "w") as f:\n        f.write(text)\nclass Peer:\n    """Another peer on the network."""\n    def __init__(self, files):\n        self.files, self.histories = files, []\n    def hello(self, url):\n        return True\n    def query(self, name, history=()):\n        self.histories.append(list(history))\n        if name in self.files:\n            return Binary(self.files[name])\n        raise Fault(1, f"Could not find {name}")\nfor port, files in [(4243, {}), (4244, {"cake.txt": b"Carrot cake"})]:\n    Server(("localhost", port)).register_instance(Peer(files))\nServer.peers = {port: server.instance for port, server in Server.made.items()}\n')
def test_a_long_way_from_home():
    import pathlib
    from xmlrpc.client import Fault
    from xmlrpc.server import SimpleXMLRPCServer
    assert "Node" in ns, "Define the class Node (the task names it)"
    peers = SimpleXMLRPCServer.peers
    node = Node("http://localhost:4242", "shared", "s3cret")
    def refused(call, *args):
        """The Fault this call raises, or None."""
        try:
            call(*args)
        except Fault as fault:
            return fault
    def content(answer):
        return bytes(getattr(answer, "data", answer))

    node.hello("http://localhost:4244")
    assert refused(node.query, "cake.txt", [f"http://localhost:{n}" for n in range(5000, 5050)]), "A question that already passed 50 peers should stop with a Fault"
    assert not peers[4244].histories, "A question that already passed 50 peers was sent on to another one"


@case('Good requests still work', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared")\nfor path, text in [("shared/tea.txt", "Green tea"), ("secret.txt", "TOP SECRET")]:\n    with open(path, "w") as f:\n        f.write(text)\nclass Peer:\n    """Another peer on the network."""\n    def __init__(self, files):\n        self.files, self.histories = files, []\n    def hello(self, url):\n        return True\n    def query(self, name, history=()):\n        self.histories.append(list(history))\n        if name in self.files:\n            return Binary(self.files[name])\n        raise Fault(1, f"Could not find {name}")\nfor port, files in [(4243, {}), (4244, {"cake.txt": b"Carrot cake"})]:\n    Server(("localhost", port)).register_instance(Peer(files))\nServer.peers = {port: server.instance for port, server in Server.made.items()}\n')
def test_good_requests_still_work():
    import pathlib
    from xmlrpc.client import Fault
    from xmlrpc.server import SimpleXMLRPCServer
    assert "Node" in ns, "Define the class Node (the task names it)"
    peers = SimpleXMLRPCServer.peers
    node = Node("http://localhost:4242", "shared", "s3cret")
    def refused(call, *args):
        """The Fault this call raises, or None."""
        try:
            call(*args)
        except Fault as fault:
            return fault
    def content(answer):
        return bytes(getattr(answer, "data", answer))

    assert content(node.query("tea.txt", [])) == b"Green tea", "tea.txt is in the folder, so query should return it"
    node.hello("http://localhost:4244")
    node.fetch("cake.txt", "s3cret")
    assert pathlib.Path("shared/cake.txt").read_bytes() == b"Carrot cake", "fetch should still save a file from another peer"
    assert refused(node.fetch, "tea.txt", "guess"), "fetch with the wrong secret should still raise a Fault"
