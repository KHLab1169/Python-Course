"""Hidden tests for exercise P8.1b, "List files".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Only files, sorted', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\nimport os\nos.makedirs("shared/old")\nfor name in ("tea.txt", "cake.txt", "milk.txt"):\n    open(os.path.join("shared", name), "w").close()\n', static=True)
def test_only_files_sorted():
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

    got = call("list_files")
    assert got == ["cake.txt", "milk.txt", "tea.txt"], f"The folder shared has the files cake.txt, milk.txt and tea.txt, and a folder old. list_files() gave {got!r}"


@case('The folder is made if needed', setup='import xmlrpc.client, xmlrpc.server\nfrom xmlrpc.client import Binary, Fault\nclass Server:\n    """Keeps the functions a program offers, instead of opening a port."""\n    made = {}\n    def __init__(self, addr, *args, **options):\n        self.functions, self.instance = {}, None\n        Server.made[addr[1]] = self\n    def register_function(self, function=None, name=None):\n        if function is None:\n            return lambda f: self.register_function(f, name)\n        self.functions[name or function.__name__] = function\n        return function\n    def register_instance(self, instance, allow_dotted_names=False):\n        self.instance = instance\n    def call(self, name, *args):\n        function = self.functions.get(name) or getattr(self.instance, name, None)\n        if function is None:\n            raise Fault(1, f\'method "{name}" is not supported\')\n        try:\n            return function(*args)\n        except Fault:\n            raise\n        except Exception as error:\n            raise Fault(1, f"{type(error)}:{error}")\n    def serve_forever(self, *args, **options):\n        pass\n    register_introspection_functions = register_multicall_functions = shutdown = server_close = handle_request = serve_forever\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nclass Proxy:\n    """Calls a peer in this same program. A peer nobody started can\'t be reached."""\n    asked = []\n    def __init__(self, uri, *args, **options):\n        self._port = int(uri.rstrip("/").rsplit(":", 1)[1])\n    def __getattr__(self, name):\n        if name.startswith("_"):\n            raise AttributeError(name)\n        def call(*args):\n            Proxy.asked.append((self._port, name))\n            if self._port not in Server.made:\n                raise ConnectionRefusedError("Connection refused")\n            return Server.made[self._port].call(name, *args)\n        return call\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module, name, fake in [(xmlrpc.server, "SimpleXMLRPCServer", Server), (xmlrpc.client, "ServerProxy", Proxy), (xmlrpc.client, "Server", Proxy)]:\n    undo.append(lambda module=module, name=name, real=getattr(module, name): setattr(module, name, real))\n    setattr(module, name, fake)\n', static=True)
def test_the_folder_is_made_if_needed():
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

    assert pathlib.Path("shared").is_dir(), "If the folder shared doesn't exist, the server should create it"
    assert call("list_files") == [], "A new folder has no files"
