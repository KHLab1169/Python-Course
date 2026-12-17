"""Hidden tests for exercise P8.2a, "Query and fetch".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Its own files first', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared")\nfor path, text in [("shared/tea.txt", "Green tea"), ("secret.txt", "TOP SECRET")]:\n    with open(path, "w") as f:\n        f.write(text)\nclass Peer:\n    """Another peer on the network."""\n    def __init__(self, files):\n        self.files, self.histories = files, []\n    def hello(self, url):\n        return True\n    def query(self, name, history=()):\n        self.histories.append(list(history))\n        if name in self.files:\n            return Binary(self.files[name])\n        raise Fault(1, f"Could not find {name}")\nfor port, files in [(4243, {}), (4244, {"cake.txt": b"Carrot cake"})]:\n    Server(("localhost", port)).register_instance(Peer(files))\nServer.peers = {port: server.instance for port, server in Server.made.items()}\n')
def test_its_own_files_first():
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

    assert content(node.query("tea.txt", [])) == b"Green tea", "query should return what is in the peer's own file"
    assert not peers[4243].histories, "The file was here, but the peer still asked others"


@case('Then the peers it knows', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared")\nfor path, text in [("shared/tea.txt", "Green tea"), ("secret.txt", "TOP SECRET")]:\n    with open(path, "w") as f:\n        f.write(text)\nclass Peer:\n    """Another peer on the network."""\n    def __init__(self, files):\n        self.files, self.histories = files, []\n    def hello(self, url):\n        return True\n    def query(self, name, history=()):\n        self.histories.append(list(history))\n        if name in self.files:\n            return Binary(self.files[name])\n        raise Fault(1, f"Could not find {name}")\nfor port, files in [(4243, {}), (4244, {"cake.txt": b"Carrot cake"})]:\n    Server(("localhost", port)).register_instance(Peer(files))\nServer.peers = {port: server.instance for port, server in Server.made.items()}\n')
def test_then_the_peers_it_knows():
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

    node.hello("http://localhost:4299")
    node.hello("http://localhost:4243")
    node.hello("http://localhost:4244")
    node.fetch("cake.txt", "s3cret")
    file = pathlib.Path("shared/cake.txt")
    assert file.exists() and file.read_bytes() == b"Carrot cake", "One of the three known peers has cake.txt, so fetch should save it in the folder. One of them is offline, and one doesn't have it"
    assert any("http://localhost:4242" in h for h in peers[4244].histories), "Pass your own URL along in history, so the question can't come back to you"


@case('Nobody has it, or asked already', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared")\nfor path, text in [("shared/tea.txt", "Green tea"), ("secret.txt", "TOP SECRET")]:\n    with open(path, "w") as f:\n        f.write(text)\nclass Peer:\n    """Another peer on the network."""\n    def __init__(self, files):\n        self.files, self.histories = files, []\n    def hello(self, url):\n        return True\n    def query(self, name, history=()):\n        self.histories.append(list(history))\n        if name in self.files:\n            return Binary(self.files[name])\n        raise Fault(1, f"Could not find {name}")\nfor port, files in [(4243, {}), (4244, {"cake.txt": b"Carrot cake"})]:\n    Server(("localhost", port)).register_instance(Peer(files))\nServer.peers = {port: server.instance for port, server in Server.made.items()}\n')
def test_nobody_has_it_or_asked_already():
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

    alone = Node("http://localhost:4250", "shared", "s3cret")
    alone.hello("http://localhost:4299")
    assert refused(alone.query, "nothing.txt", []), "The only known peer is offline: raise a Fault that says the file wasn't found"
    node.hello("http://localhost:4243")
    assert refused(node.query, "nothing.txt", []), "When no peer has the file, raise a Fault"
    asked = len(peers[4243].histories)
    assert refused(node.query, "nothing.txt", ["http://localhost:4243"]), "When no peer has the file, raise a Fault"
    assert len(peers[4243].histories) == asked, "A peer that is in history was asked again"


@case('The secret', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared")\nfor path, text in [("shared/tea.txt", "Green tea"), ("secret.txt", "TOP SECRET")]:\n    with open(path, "w") as f:\n        f.write(text)\nclass Peer:\n    """Another peer on the network."""\n    def __init__(self, files):\n        self.files, self.histories = files, []\n    def hello(self, url):\n        return True\n    def query(self, name, history=()):\n        self.histories.append(list(history))\n        if name in self.files:\n            return Binary(self.files[name])\n        raise Fault(1, f"Could not find {name}")\nfor port, files in [(4243, {}), (4244, {"cake.txt": b"Carrot cake"})]:\n    Server(("localhost", port)).register_instance(Peer(files))\nServer.peers = {port: server.instance for port, server in Server.made.items()}\n')
def test_the_secret():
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
    assert refused(node.fetch, "cake.txt", "guess"), "fetch with the wrong secret should raise a Fault"
    assert not pathlib.Path("shared/cake.txt").exists(), "fetch with the wrong secret still saved the file"
