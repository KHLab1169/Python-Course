"""Hidden tests for exercise A10.1a, "Public API client".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Retries what can succeed later', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, time, types\n__name__ = "requests"\nclass RequestException(IOError):\n    def __init__(self, *args, response=None, request=None):\n        super().__init__(*args)\n        self.response = response\nkinds = {"RequestException": RequestException}\nfor name, base in [("HTTPError", "RequestException"), ("ConnectionError", "RequestException"), ("Timeout", "RequestException"), ("ConnectTimeout", "Timeout"), ("ReadTimeout", "Timeout"), ("JSONDecodeError", "RequestException"), ("TooManyRedirects", "RequestException")]:\n    kinds[name] = type(name, (kinds[base],), {"__module__": "requests"})\nrequests, errors = types.ModuleType("requests"), types.ModuleType("requests.exceptions")\nclass Response:\n    def __init__(self, status, data, url="https://api.test"):\n        self.status_code, self.data, self.url, self.ok = status, data, url, status < 400\n        self.reason, self.headers, self.text = "fake", {}, str(data)\n    def json(self):\n        return self.data\n    def raise_for_status(self):\n        if not self.ok:\n            raise kinds["HTTPError"](f"{self.status_code} for {self.url}", response=self)\nclass Session:\n    """answer(url, params) gives a Response or an exception to raise; every call is written down."""\n    def __init__(self, answer=None):\n        self.answer, self.calls, self.headers = answer, [], {}\n    def request(self, method, url, params=None, timeout=None, **more):\n        self.calls.append(types.SimpleNamespace(method=method.upper(), url=url, params=dict(params or {}), timeout=timeout))\n        if len(self.calls) > 200:\n            raise SystemExit("more than 200 requests: does this ever stop?")\n        if self.answer is None:\n            raise kinds["ConnectionError"]("this page has no network")\n        result = self.answer(url, dict(params or {}))\n        if isinstance(result, Exception):\n            raise result\n        return result\n    def get(self, url, params=None, **more):\n        return self.request("GET", url, params, **more)\n    def close(self):\n        pass\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module in (requests, errors):\n    module.__dict__.update(kinds)\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\nrequests.exceptions, requests.Session, requests.session, requests.Response = errors, Session, Session, Response\nrequests.get = lambda url, **more: Session().get(url, **more)\nwaits = requests.waits = []\ntime.sleep = waits.append\n')
def test_retries_what_can_succeed_later():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import requests
    get_json = find("get_json", "client")
    steps = [requests.Response(503, None), requests.Timeout("slow"), requests.Response(200, {"id": 1})]
    session = requests.Session(lambda url, params: steps.pop(0))
    requests.waits.clear()
    got = get_json(session, "https://api.test/items/1")
    assert got == {"id": 1}, f"after a 503 and a timeout, the third answer was fine, so get_json should return its data, but it returned {got!r}"
    waits = [w for w in requests.waits if w]
    assert len(waits) >= 2, f"get_json should wait before each retry: with 2 retries it slept {len(waits)} times"
    assert waits[1] > waits[0], f"each wait should be longer than the one before, but they were {waits}"
    for problem in [requests.ConnectionError("down"), requests.Response(429, None), requests.Response(500, None)]:
        steps = [problem, requests.Response(200, [])]
        name = type(problem).__name__ if isinstance(problem, Exception) else f"status {problem.status_code}"
        try:
            got = get_json(session, "https://api.test/items")
        except Exception as error:
            raise AssertionError(f"get_json should try again after {name}, but it raised {type(error).__name__}: {error}") from None
        assert got == [], f"after {name} and then a good answer, get_json should return the data, but it returned {got!r}"


@case('Gives up in the end', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, time, types\n__name__ = "requests"\nclass RequestException(IOError):\n    def __init__(self, *args, response=None, request=None):\n        super().__init__(*args)\n        self.response = response\nkinds = {"RequestException": RequestException}\nfor name, base in [("HTTPError", "RequestException"), ("ConnectionError", "RequestException"), ("Timeout", "RequestException"), ("ConnectTimeout", "Timeout"), ("ReadTimeout", "Timeout"), ("JSONDecodeError", "RequestException"), ("TooManyRedirects", "RequestException")]:\n    kinds[name] = type(name, (kinds[base],), {"__module__": "requests"})\nrequests, errors = types.ModuleType("requests"), types.ModuleType("requests.exceptions")\nclass Response:\n    def __init__(self, status, data, url="https://api.test"):\n        self.status_code, self.data, self.url, self.ok = status, data, url, status < 400\n        self.reason, self.headers, self.text = "fake", {}, str(data)\n    def json(self):\n        return self.data\n    def raise_for_status(self):\n        if not self.ok:\n            raise kinds["HTTPError"](f"{self.status_code} for {self.url}", response=self)\nclass Session:\n    """answer(url, params) gives a Response or an exception to raise; every call is written down."""\n    def __init__(self, answer=None):\n        self.answer, self.calls, self.headers = answer, [], {}\n    def request(self, method, url, params=None, timeout=None, **more):\n        self.calls.append(types.SimpleNamespace(method=method.upper(), url=url, params=dict(params or {}), timeout=timeout))\n        if len(self.calls) > 200:\n            raise SystemExit("more than 200 requests: does this ever stop?")\n        if self.answer is None:\n            raise kinds["ConnectionError"]("this page has no network")\n        result = self.answer(url, dict(params or {}))\n        if isinstance(result, Exception):\n            raise result\n        return result\n    def get(self, url, params=None, **more):\n        return self.request("GET", url, params, **more)\n    def close(self):\n        pass\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module in (requests, errors):\n    module.__dict__.update(kinds)\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\nrequests.exceptions, requests.Session, requests.session, requests.Response = errors, Session, Session, Response\nrequests.get = lambda url, **more: Session().get(url, **more)\nwaits = requests.waits = []\ntime.sleep = waits.append\n')
def test_gives_up_in_the_end():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import requests
    get_json = find("get_json", "client")
    for answer, name in [(requests.Response(503, None), "a 503"), (requests.ConnectionError("down"), "a connection error")]:
        session = requests.Session(lambda url, params: answer)
        try:
            got = get_json(session, "https://api.test/items")
        except Exception:
            pass
        else:
            raise AssertionError(f"every try gave {name}, so get_json should raise an error, but it returned {got!r}")
        assert 2 <= len(session.calls) <= 20, f"with {name} every time, get_json should try a few times and then stop; it made {len(session.calls)} requests"


@case('A 404 fails straight away', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, time, types\n__name__ = "requests"\nclass RequestException(IOError):\n    def __init__(self, *args, response=None, request=None):\n        super().__init__(*args)\n        self.response = response\nkinds = {"RequestException": RequestException}\nfor name, base in [("HTTPError", "RequestException"), ("ConnectionError", "RequestException"), ("Timeout", "RequestException"), ("ConnectTimeout", "Timeout"), ("ReadTimeout", "Timeout"), ("JSONDecodeError", "RequestException"), ("TooManyRedirects", "RequestException")]:\n    kinds[name] = type(name, (kinds[base],), {"__module__": "requests"})\nrequests, errors = types.ModuleType("requests"), types.ModuleType("requests.exceptions")\nclass Response:\n    def __init__(self, status, data, url="https://api.test"):\n        self.status_code, self.data, self.url, self.ok = status, data, url, status < 400\n        self.reason, self.headers, self.text = "fake", {}, str(data)\n    def json(self):\n        return self.data\n    def raise_for_status(self):\n        if not self.ok:\n            raise kinds["HTTPError"](f"{self.status_code} for {self.url}", response=self)\nclass Session:\n    """answer(url, params) gives a Response or an exception to raise; every call is written down."""\n    def __init__(self, answer=None):\n        self.answer, self.calls, self.headers = answer, [], {}\n    def request(self, method, url, params=None, timeout=None, **more):\n        self.calls.append(types.SimpleNamespace(method=method.upper(), url=url, params=dict(params or {}), timeout=timeout))\n        if len(self.calls) > 200:\n            raise SystemExit("more than 200 requests: does this ever stop?")\n        if self.answer is None:\n            raise kinds["ConnectionError"]("this page has no network")\n        result = self.answer(url, dict(params or {}))\n        if isinstance(result, Exception):\n            raise result\n        return result\n    def get(self, url, params=None, **more):\n        return self.request("GET", url, params, **more)\n    def close(self):\n        pass\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module in (requests, errors):\n    module.__dict__.update(kinds)\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\nrequests.exceptions, requests.Session, requests.session, requests.Response = errors, Session, Session, Response\nrequests.get = lambda url, **more: Session().get(url, **more)\nwaits = requests.waits = []\ntime.sleep = waits.append\n')
def test_a_404_fails_straight_away():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import requests
    get_json = find("get_json", "client")
    for status in (404, 400):
        session = requests.Session(lambda url, params: requests.Response(status, {"error": "no"}))
        try:
            got = get_json(session, "https://api.test/nope")
        except Exception:
            pass
        else:
            raise AssertionError(f"get_json should raise an error for status {status}, but it returned {got!r}")
        assert len(session.calls) == 1, f"status {status} won't change on a second try, but get_json made {len(session.calls)} requests"


@case('Every request has a timeout', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, time, types\n__name__ = "requests"\nclass RequestException(IOError):\n    def __init__(self, *args, response=None, request=None):\n        super().__init__(*args)\n        self.response = response\nkinds = {"RequestException": RequestException}\nfor name, base in [("HTTPError", "RequestException"), ("ConnectionError", "RequestException"), ("Timeout", "RequestException"), ("ConnectTimeout", "Timeout"), ("ReadTimeout", "Timeout"), ("JSONDecodeError", "RequestException"), ("TooManyRedirects", "RequestException")]:\n    kinds[name] = type(name, (kinds[base],), {"__module__": "requests"})\nrequests, errors = types.ModuleType("requests"), types.ModuleType("requests.exceptions")\nclass Response:\n    def __init__(self, status, data, url="https://api.test"):\n        self.status_code, self.data, self.url, self.ok = status, data, url, status < 400\n        self.reason, self.headers, self.text = "fake", {}, str(data)\n    def json(self):\n        return self.data\n    def raise_for_status(self):\n        if not self.ok:\n            raise kinds["HTTPError"](f"{self.status_code} for {self.url}", response=self)\nclass Session:\n    """answer(url, params) gives a Response or an exception to raise; every call is written down."""\n    def __init__(self, answer=None):\n        self.answer, self.calls, self.headers = answer, [], {}\n    def request(self, method, url, params=None, timeout=None, **more):\n        self.calls.append(types.SimpleNamespace(method=method.upper(), url=url, params=dict(params or {}), timeout=timeout))\n        if len(self.calls) > 200:\n            raise SystemExit("more than 200 requests: does this ever stop?")\n        if self.answer is None:\n            raise kinds["ConnectionError"]("this page has no network")\n        result = self.answer(url, dict(params or {}))\n        if isinstance(result, Exception):\n            raise result\n        return result\n    def get(self, url, params=None, **more):\n        return self.request("GET", url, params, **more)\n    def close(self):\n        pass\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module in (requests, errors):\n    module.__dict__.update(kinds)\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\nrequests.exceptions, requests.Session, requests.session, requests.Response = errors, Session, Session, Response\nrequests.get = lambda url, **more: Session().get(url, **more)\nwaits = requests.waits = []\ntime.sleep = waits.append\n')
def test_every_request_has_a_timeout():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import requests
    get_json = find("get_json", "client")
    session = requests.Session(lambda url, params: requests.Response(200, []))
    get_json(session, "https://api.test/items")
    assert session.calls[0].timeout, "session.get was called without a timeout, so a silent server would stop your program for ever"


@case('Every page, once', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, time, types\n__name__ = "requests"\nclass RequestException(IOError):\n    def __init__(self, *args, response=None, request=None):\n        super().__init__(*args)\n        self.response = response\nkinds = {"RequestException": RequestException}\nfor name, base in [("HTTPError", "RequestException"), ("ConnectionError", "RequestException"), ("Timeout", "RequestException"), ("ConnectTimeout", "Timeout"), ("ReadTimeout", "Timeout"), ("JSONDecodeError", "RequestException"), ("TooManyRedirects", "RequestException")]:\n    kinds[name] = type(name, (kinds[base],), {"__module__": "requests"})\nrequests, errors = types.ModuleType("requests"), types.ModuleType("requests.exceptions")\nclass Response:\n    def __init__(self, status, data, url="https://api.test"):\n        self.status_code, self.data, self.url, self.ok = status, data, url, status < 400\n        self.reason, self.headers, self.text = "fake", {}, str(data)\n    def json(self):\n        return self.data\n    def raise_for_status(self):\n        if not self.ok:\n            raise kinds["HTTPError"](f"{self.status_code} for {self.url}", response=self)\nclass Session:\n    """answer(url, params) gives a Response or an exception to raise; every call is written down."""\n    def __init__(self, answer=None):\n        self.answer, self.calls, self.headers = answer, [], {}\n    def request(self, method, url, params=None, timeout=None, **more):\n        self.calls.append(types.SimpleNamespace(method=method.upper(), url=url, params=dict(params or {}), timeout=timeout))\n        if len(self.calls) > 200:\n            raise SystemExit("more than 200 requests: does this ever stop?")\n        if self.answer is None:\n            raise kinds["ConnectionError"]("this page has no network")\n        result = self.answer(url, dict(params or {}))\n        if isinstance(result, Exception):\n            raise result\n        return result\n    def get(self, url, params=None, **more):\n        return self.request("GET", url, params, **more)\n    def close(self):\n        pass\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module in (requests, errors):\n    module.__dict__.update(kinds)\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\nrequests.exceptions, requests.Session, requests.session, requests.Response = errors, Session, Session, Response\nrequests.get = lambda url, **more: Session().get(url, **more)\nwaits = requests.waits = []\ntime.sleep = waits.append\n')
def test_every_page_once():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import requests
    from urllib.parse import parse_qsl, urlsplit
    fetch_all = find("fetch_all", "client")
    for total in (45, 40, 0):
        items = [{"id": i} for i in range(1, total + 1)]
        def answer(url, params):
            params = {**dict(parse_qsl(urlsplit(url).query)), **params}
            assert "_page" in params and "_limit" in params, f"ask for pages with _page and _limit; this request had {params}"
            start = (int(params["_page"]) - 1) * int(params["_limit"])
            return requests.Response(200, items[start:start + int(params["_limit"])])
        session = requests.Session(answer)
        got = [item["id"] for item in fetch_all(session, "/posts", page_size=20)]
        assert got == [item["id"] for item in items], f"with {total} items and 20 on a page, fetch_all should give all {total} once and in order, but it gave {len(got)}: {got}"
        assert "/posts" in session.calls[0].url, f"fetch_all(session, '/posts') should ask for an address with /posts, but it asked for {session.calls[0].url}"
