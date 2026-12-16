"""Hidden tests for exercise S3.3b, "OSV lookup".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Advisories and fixed versions', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport io, json, socket\nundo.append(lambda real=socket.create_connection: setattr(socket, "create_connection", real))\nclass Wire:\n    """The client\'s end of a connection: it answers once a whole request has arrived."""\n    def __init__(self, app):\n        self.app, self.sent = app, b""\n    def sendall(self, data):\n        self.sent += data if isinstance(data, bytes) else b"".join(data)\n    send = sendall\n    def makefile(self, *mode, **more):\n        head, _, body = self.sent.partition(b"\\r\\n\\r\\n")\n        self.sent = b""\n        first, *lines = head.decode("latin-1").split("\\r\\n")\n        method, path, _ = first.split(" ", 2)\n        headers = {k.strip().lower(): v.strip() for k, _, v in (line.partition(":") for line in lines)}\n        status, extra, text = self.app.answer(method, path, headers, body)\n        data = text.encode()\n        kind = "application/json" if text.startswith("{") else "text/html; charset=utf-8"\n        lines = [f"HTTP/1.1 {status} {\'OK\' if status == 200 else \'Found\' if status == 302 else \'Error\'}", f"Content-Type: {kind}", f"Content-Length: {len(data)}", "Connection: close"]\n        lines += [f"{k}: {v}" for k, v in extra.items()]\n        return io.BytesIO("\\r\\n".join(lines).encode() + b"\\r\\n\\r\\n" + data)\n    def __getattr__(self, name):\n        return lambda *rest, **more: None\nclass Database:\n    """Stands in for api.osv.dev, with made-up advisories."""\n    ADVISORIES = {\n        "OSV-TEST-1": {"id": "OSV-TEST-1", "summary": "Made-up advisory one", "affected": [\n            {"package": {"name": "flask", "ecosystem": "npm"}, "ranges": [{"type": "SEMVER", "events": [{"introduced": "0"}, {"fixed": "9.9.9"}]}]},\n            {"package": {"name": "Flask", "ecosystem": "PyPI"}, "ranges": [{"type": "ECOSYSTEM", "events": [{"introduced": "0"}, {"fixed": "2.2.5"}]}]}]},\n        "OSV-TEST-2": {"id": "OSV-TEST-2", "summary": "Made-up advisory two", "affected": [\n            {"package": {"name": "pyyaml", "ecosystem": "PyPI"}, "ranges": [{"type": "ECOSYSTEM", "events": [{"introduced": "0"}]}]}]}}\n    def __init__(self):\n        self.calls, self.waits = [], []\n    def answer(self, method, path, headers, body):\n        self.calls.append((method, path))\n        if method == "POST" and path == "/v1/querybatch":\n            results = []\n            for query in json.loads(body)["queries"]:\n                found = {("flask", "2.0.1"): ["OSV-TEST-1"], ("pyyaml", "5.3.1"): ["OSV-TEST-2"]}.get((query["package"]["name"].lower(), query["version"]))\n                results.append({"vulns": [{"id": i, "modified": "2026-01-01T00:00:00Z"} for i in found]} if found and query["package"]["ecosystem"] == "PyPI" else {})\n            return 200, {}, json.dumps({"results": results})\n        if path.startswith("/v1/vulns/") and path.split("/")[-1] in self.ADVISORIES:\n            return 200, {}, json.dumps(self.ADVISORIES[path.split("/")[-1]])\n        return 404, {}, json.dumps({"code": 5, "message": "not found"})\ndatabase = socket.osv = Database()\ndef connect(address, timeout=None, *rest, **more):\n    database.waits.append(timeout if isinstance(timeout, (int, float)) else None)\n    return Wire(database)\nsocket.create_connection = connect\n')
def test_advisories_and_fixed_versions():
    def pick(name, where):
        """The learner's function or class, from whichever of their files defines it."""
        import importlib, pathlib, re, sys
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        for file, text in zip(parts[1::2], parts[2::2]):
            if not file.endswith(".py") or not pathlib.Path(file).exists() or not re.search(rf"(?m)^(?:(?:async )?def|class) {name}\b|^{name}\s*[:=]", text):
                continue
            path = list(pathlib.PurePath(file).with_suffix("").parts)
            start = path.index("src") + 1 if "src" in path else 0
            if path[-1] == "__init__":
                path.pop()
            for other, module in list(sys.modules.items()):
                if other.split(".")[0] == path[start] and getattr(module, "__fake__", False):
                    del sys.modules[other]
            sys.path.insert(0, str(pathlib.Path(*path[:start]).resolve()))
            importlib.invalidate_caches()
            return getattr(importlib.import_module(".".join(path[start:])), name)
        if name in ns:
            return ns[name]
        raise AssertionError(f"Define {name} in {where} (the task names it)")

    import pathlib, socket
    OSVClient, Dependency = pick("OSVClient", "osv.py"), pick("Dependency", "deps.py")
    cache = pathlib.Path("osv-cache.json")
    deps = [Dependency("rich", "13.7.0"), Dependency("flask", "2.0.1"), Dependency("pyyaml", "5.3.1")]
    def check(packages=deps):
        socket.osv.calls.clear()
        return list(OSVClient("http://osv.test", cache).check(packages))

    got = check()
    found = sorted((v.package, v.id) for v in got)
    assert found == [("flask", "OSV-TEST-1"), ("pyyaml", "OSV-TEST-2")], f"flask 2.0.1 has the advisory OSV-TEST-1, pyyaml 5.3.1 has OSV-TEST-2 and rich has none, but check gave {found}"
    fixed = {v.package: v.fixed for v in got}
    assert fixed["flask"] == "2.2.5", f"flask is fixed in 2.2.5 (look at the PyPI part of the advisory), but fixed is {fixed['flask']!r}"
    assert fixed["pyyaml"] is None, f"the advisory for pyyaml has no fixed version, so fixed should be None, but it is {fixed['pyyaml']!r}"


@case('One batch request', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport io, json, socket\nundo.append(lambda real=socket.create_connection: setattr(socket, "create_connection", real))\nclass Wire:\n    """The client\'s end of a connection: it answers once a whole request has arrived."""\n    def __init__(self, app):\n        self.app, self.sent = app, b""\n    def sendall(self, data):\n        self.sent += data if isinstance(data, bytes) else b"".join(data)\n    send = sendall\n    def makefile(self, *mode, **more):\n        head, _, body = self.sent.partition(b"\\r\\n\\r\\n")\n        self.sent = b""\n        first, *lines = head.decode("latin-1").split("\\r\\n")\n        method, path, _ = first.split(" ", 2)\n        headers = {k.strip().lower(): v.strip() for k, _, v in (line.partition(":") for line in lines)}\n        status, extra, text = self.app.answer(method, path, headers, body)\n        data = text.encode()\n        kind = "application/json" if text.startswith("{") else "text/html; charset=utf-8"\n        lines = [f"HTTP/1.1 {status} {\'OK\' if status == 200 else \'Found\' if status == 302 else \'Error\'}", f"Content-Type: {kind}", f"Content-Length: {len(data)}", "Connection: close"]\n        lines += [f"{k}: {v}" for k, v in extra.items()]\n        return io.BytesIO("\\r\\n".join(lines).encode() + b"\\r\\n\\r\\n" + data)\n    def __getattr__(self, name):\n        return lambda *rest, **more: None\nclass Database:\n    """Stands in for api.osv.dev, with made-up advisories."""\n    ADVISORIES = {\n        "OSV-TEST-1": {"id": "OSV-TEST-1", "summary": "Made-up advisory one", "affected": [\n            {"package": {"name": "flask", "ecosystem": "npm"}, "ranges": [{"type": "SEMVER", "events": [{"introduced": "0"}, {"fixed": "9.9.9"}]}]},\n            {"package": {"name": "Flask", "ecosystem": "PyPI"}, "ranges": [{"type": "ECOSYSTEM", "events": [{"introduced": "0"}, {"fixed": "2.2.5"}]}]}]},\n        "OSV-TEST-2": {"id": "OSV-TEST-2", "summary": "Made-up advisory two", "affected": [\n            {"package": {"name": "pyyaml", "ecosystem": "PyPI"}, "ranges": [{"type": "ECOSYSTEM", "events": [{"introduced": "0"}]}]}]}}\n    def __init__(self):\n        self.calls, self.waits = [], []\n    def answer(self, method, path, headers, body):\n        self.calls.append((method, path))\n        if method == "POST" and path == "/v1/querybatch":\n            results = []\n            for query in json.loads(body)["queries"]:\n                found = {("flask", "2.0.1"): ["OSV-TEST-1"], ("pyyaml", "5.3.1"): ["OSV-TEST-2"]}.get((query["package"]["name"].lower(), query["version"]))\n                results.append({"vulns": [{"id": i, "modified": "2026-01-01T00:00:00Z"} for i in found]} if found and query["package"]["ecosystem"] == "PyPI" else {})\n            return 200, {}, json.dumps({"results": results})\n        if path.startswith("/v1/vulns/") and path.split("/")[-1] in self.ADVISORIES:\n            return 200, {}, json.dumps(self.ADVISORIES[path.split("/")[-1]])\n        return 404, {}, json.dumps({"code": 5, "message": "not found"})\ndatabase = socket.osv = Database()\ndef connect(address, timeout=None, *rest, **more):\n    database.waits.append(timeout if isinstance(timeout, (int, float)) else None)\n    return Wire(database)\nsocket.create_connection = connect\n')
def test_one_batch_request():
    def pick(name, where):
        """The learner's function or class, from whichever of their files defines it."""
        import importlib, pathlib, re, sys
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        for file, text in zip(parts[1::2], parts[2::2]):
            if not file.endswith(".py") or not pathlib.Path(file).exists() or not re.search(rf"(?m)^(?:(?:async )?def|class) {name}\b|^{name}\s*[:=]", text):
                continue
            path = list(pathlib.PurePath(file).with_suffix("").parts)
            start = path.index("src") + 1 if "src" in path else 0
            if path[-1] == "__init__":
                path.pop()
            for other, module in list(sys.modules.items()):
                if other.split(".")[0] == path[start] and getattr(module, "__fake__", False):
                    del sys.modules[other]
            sys.path.insert(0, str(pathlib.Path(*path[:start]).resolve()))
            importlib.invalidate_caches()
            return getattr(importlib.import_module(".".join(path[start:])), name)
        if name in ns:
            return ns[name]
        raise AssertionError(f"Define {name} in {where} (the task names it)")

    import pathlib, socket
    OSVClient, Dependency = pick("OSVClient", "osv.py"), pick("Dependency", "deps.py")
    cache = pathlib.Path("osv-cache.json")
    deps = [Dependency("rich", "13.7.0"), Dependency("flask", "2.0.1"), Dependency("pyyaml", "5.3.1")]
    def check(packages=deps):
        socket.osv.calls.clear()
        return list(OSVClient("http://osv.test", cache).check(packages))

    check()
    batches = [call for call in socket.osv.calls if call == ("POST", "/v1/querybatch")]
    assert len(batches) == 1, f"three packages fit in one request to /v1/querybatch, but there were {len(batches)}"
    assert all(socket.osv.waits), "a request was made without a timeout"


@case('Details are cached', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport io, json, socket\nundo.append(lambda real=socket.create_connection: setattr(socket, "create_connection", real))\nclass Wire:\n    """The client\'s end of a connection: it answers once a whole request has arrived."""\n    def __init__(self, app):\n        self.app, self.sent = app, b""\n    def sendall(self, data):\n        self.sent += data if isinstance(data, bytes) else b"".join(data)\n    send = sendall\n    def makefile(self, *mode, **more):\n        head, _, body = self.sent.partition(b"\\r\\n\\r\\n")\n        self.sent = b""\n        first, *lines = head.decode("latin-1").split("\\r\\n")\n        method, path, _ = first.split(" ", 2)\n        headers = {k.strip().lower(): v.strip() for k, _, v in (line.partition(":") for line in lines)}\n        status, extra, text = self.app.answer(method, path, headers, body)\n        data = text.encode()\n        kind = "application/json" if text.startswith("{") else "text/html; charset=utf-8"\n        lines = [f"HTTP/1.1 {status} {\'OK\' if status == 200 else \'Found\' if status == 302 else \'Error\'}", f"Content-Type: {kind}", f"Content-Length: {len(data)}", "Connection: close"]\n        lines += [f"{k}: {v}" for k, v in extra.items()]\n        return io.BytesIO("\\r\\n".join(lines).encode() + b"\\r\\n\\r\\n" + data)\n    def __getattr__(self, name):\n        return lambda *rest, **more: None\nclass Database:\n    """Stands in for api.osv.dev, with made-up advisories."""\n    ADVISORIES = {\n        "OSV-TEST-1": {"id": "OSV-TEST-1", "summary": "Made-up advisory one", "affected": [\n            {"package": {"name": "flask", "ecosystem": "npm"}, "ranges": [{"type": "SEMVER", "events": [{"introduced": "0"}, {"fixed": "9.9.9"}]}]},\n            {"package": {"name": "Flask", "ecosystem": "PyPI"}, "ranges": [{"type": "ECOSYSTEM", "events": [{"introduced": "0"}, {"fixed": "2.2.5"}]}]}]},\n        "OSV-TEST-2": {"id": "OSV-TEST-2", "summary": "Made-up advisory two", "affected": [\n            {"package": {"name": "pyyaml", "ecosystem": "PyPI"}, "ranges": [{"type": "ECOSYSTEM", "events": [{"introduced": "0"}]}]}]}}\n    def __init__(self):\n        self.calls, self.waits = [], []\n    def answer(self, method, path, headers, body):\n        self.calls.append((method, path))\n        if method == "POST" and path == "/v1/querybatch":\n            results = []\n            for query in json.loads(body)["queries"]:\n                found = {("flask", "2.0.1"): ["OSV-TEST-1"], ("pyyaml", "5.3.1"): ["OSV-TEST-2"]}.get((query["package"]["name"].lower(), query["version"]))\n                results.append({"vulns": [{"id": i, "modified": "2026-01-01T00:00:00Z"} for i in found]} if found and query["package"]["ecosystem"] == "PyPI" else {})\n            return 200, {}, json.dumps({"results": results})\n        if path.startswith("/v1/vulns/") and path.split("/")[-1] in self.ADVISORIES:\n            return 200, {}, json.dumps(self.ADVISORIES[path.split("/")[-1]])\n        return 404, {}, json.dumps({"code": 5, "message": "not found"})\ndatabase = socket.osv = Database()\ndef connect(address, timeout=None, *rest, **more):\n    database.waits.append(timeout if isinstance(timeout, (int, float)) else None)\n    return Wire(database)\nsocket.create_connection = connect\n')
def test_details_are_cached():
    def pick(name, where):
        """The learner's function or class, from whichever of their files defines it."""
        import importlib, pathlib, re, sys
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        for file, text in zip(parts[1::2], parts[2::2]):
            if not file.endswith(".py") or not pathlib.Path(file).exists() or not re.search(rf"(?m)^(?:(?:async )?def|class) {name}\b|^{name}\s*[:=]", text):
                continue
            path = list(pathlib.PurePath(file).with_suffix("").parts)
            start = path.index("src") + 1 if "src" in path else 0
            if path[-1] == "__init__":
                path.pop()
            for other, module in list(sys.modules.items()):
                if other.split(".")[0] == path[start] and getattr(module, "__fake__", False):
                    del sys.modules[other]
            sys.path.insert(0, str(pathlib.Path(*path[:start]).resolve()))
            importlib.invalidate_caches()
            return getattr(importlib.import_module(".".join(path[start:])), name)
        if name in ns:
            return ns[name]
        raise AssertionError(f"Define {name} in {where} (the task names it)")

    import pathlib, socket
    OSVClient, Dependency = pick("OSVClient", "osv.py"), pick("Dependency", "deps.py")
    cache = pathlib.Path("osv-cache.json")
    deps = [Dependency("rich", "13.7.0"), Dependency("flask", "2.0.1"), Dependency("pyyaml", "5.3.1")]
    def check(packages=deps):
        socket.osv.calls.clear()
        return list(OSVClient("http://osv.test", cache).check(packages))

    first = check()
    second = check()
    details = [path for method, path in socket.osv.calls if method == "GET"]
    assert not details, f"the details were saved in the cache file, but the second run asked again for {details}"
    show = lambda found: sorted((v.package, v.id, v.fixed or "") for v in found)
    assert show(second) == show(first), f"with the cache the result should be the same, {show(first)}, but it was {show(second)}"
