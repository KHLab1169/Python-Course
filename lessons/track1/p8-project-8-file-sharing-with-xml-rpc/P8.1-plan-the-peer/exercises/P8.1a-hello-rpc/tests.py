"""Hidden tests for exercise P8.1a, "Hello RPC".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('add over the network', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\n', static=True)
def test_add_over_the_network():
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

    start("SimpleXMLRPCServer")
    import xmlrpc.server
    assert xmlrpc.server.SimpleXMLRPCServer.made, "The program never created a SimpleXMLRPCServer"
    call = list(xmlrpc.server.SimpleXMLRPCServer.made.values())[-1].call

    assert call("add", 2, 3) == 5, f"add(2, 3) gave {call('add', 2, 3)!r}"
    assert call("add", 1.5, -2) == -0.5, f"add(1.5, -2) gave {call('add', 1.5, -2)!r}"


@case('The client asks for it', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\n', static=True)
def test_the_client_asks_for_it():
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

    start("SimpleXMLRPCServer")
    import xmlrpc.server
    assert xmlrpc.server.SimpleXMLRPCServer.made, "The program never created a SimpleXMLRPCServer"
    call = list(xmlrpc.server.SimpleXMLRPCServer.made.values())[-1].call

    assert re.search(r"ServerProxy\(", code), "The client makes a ServerProxy with the address of the server"
    assert re.search(r"\.add\(", code), "The client calls add on its ServerProxy"
