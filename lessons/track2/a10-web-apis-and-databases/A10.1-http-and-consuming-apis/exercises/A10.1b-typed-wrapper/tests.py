"""Hidden tests for exercise A10.1b, "Typed wrapper".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('One post as an object', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, time, types\n__name__ = "requests"\nclass RequestException(IOError):\n    def __init__(self, *args, response=None, request=None):\n        super().__init__(*args)\n        self.response = response\nkinds = {"RequestException": RequestException}\nfor name, base in [("HTTPError", "RequestException"), ("ConnectionError", "RequestException"), ("Timeout", "RequestException"), ("ConnectTimeout", "Timeout"), ("ReadTimeout", "Timeout"), ("JSONDecodeError", "RequestException"), ("TooManyRedirects", "RequestException")]:\n    kinds[name] = type(name, (kinds[base],), {"__module__": "requests"})\nrequests, errors = types.ModuleType("requests"), types.ModuleType("requests.exceptions")\nclass Response:\n    def __init__(self, status, data, url="https://api.test"):\n        self.status_code, self.data, self.url, self.ok = status, data, url, status < 400\n        self.reason, self.headers, self.text = "fake", {}, str(data)\n    def json(self):\n        return self.data\n    def raise_for_status(self):\n        if not self.ok:\n            raise kinds["HTTPError"](f"{self.status_code} for {self.url}", response=self)\nclass Session:\n    """answer(url, params) gives a Response or an exception to raise; every call is written down."""\n    def __init__(self, answer=None):\n        self.answer, self.calls, self.headers = answer, [], {}\n    def request(self, method, url, params=None, timeout=None, **more):\n        self.calls.append(types.SimpleNamespace(method=method.upper(), url=url, params=dict(params or {}), timeout=timeout))\n        if len(self.calls) > 200:\n            raise SystemExit("more than 200 requests: does this ever stop?")\n        if self.answer is None:\n            raise kinds["ConnectionError"]("this page has no network")\n        result = self.answer(url, dict(params or {}))\n        if isinstance(result, Exception):\n            raise result\n        return result\n    def get(self, url, params=None, **more):\n        return self.request("GET", url, params, **more)\n    def close(self):\n        pass\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module in (requests, errors):\n    module.__dict__.update(kinds)\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\nrequests.exceptions, requests.Session, requests.session, requests.Response = errors, Session, Session, Response\nrequests.get = lambda url, **more: Session().get(url, **more)\nwaits = requests.waits = []\ntime.sleep = waits.append\n')
def test_one_post_as_an_object():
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
    PlaceholderClient = find("PlaceholderClient", "placeholder")
    session = requests.Session(lambda url, params: requests.Response(200, {"id": 7, "userId": 3, "title": "Tea", "body": "Oolong"}))
    post = PlaceholderClient(session=session).post(7)
    assert not isinstance(post, (dict, str, tuple, type(None))), f"post(7) should return a Post object, but it returned {post!r}"
    for field, value in [("id", 7), ("user_id", 3), ("title", "Tea"), ("body", "Oolong")]:
        assert hasattr(post, field), f"the Post has no field {field}"
        assert getattr(post, field) == value, f"the Post's {field} should be {value!r}, but it is {getattr(post, field)!r}"
    call = session.calls[0]
    assert call.url.endswith("/posts/7"), f"post(7) should ask for .../posts/7, but it asked for {call.url}"
    assert call.timeout, "the request has no timeout"


@case('The posts of one user', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, time, types\n__name__ = "requests"\nclass RequestException(IOError):\n    def __init__(self, *args, response=None, request=None):\n        super().__init__(*args)\n        self.response = response\nkinds = {"RequestException": RequestException}\nfor name, base in [("HTTPError", "RequestException"), ("ConnectionError", "RequestException"), ("Timeout", "RequestException"), ("ConnectTimeout", "Timeout"), ("ReadTimeout", "Timeout"), ("JSONDecodeError", "RequestException"), ("TooManyRedirects", "RequestException")]:\n    kinds[name] = type(name, (kinds[base],), {"__module__": "requests"})\nrequests, errors = types.ModuleType("requests"), types.ModuleType("requests.exceptions")\nclass Response:\n    def __init__(self, status, data, url="https://api.test"):\n        self.status_code, self.data, self.url, self.ok = status, data, url, status < 400\n        self.reason, self.headers, self.text = "fake", {}, str(data)\n    def json(self):\n        return self.data\n    def raise_for_status(self):\n        if not self.ok:\n            raise kinds["HTTPError"](f"{self.status_code} for {self.url}", response=self)\nclass Session:\n    """answer(url, params) gives a Response or an exception to raise; every call is written down."""\n    def __init__(self, answer=None):\n        self.answer, self.calls, self.headers = answer, [], {}\n    def request(self, method, url, params=None, timeout=None, **more):\n        self.calls.append(types.SimpleNamespace(method=method.upper(), url=url, params=dict(params or {}), timeout=timeout))\n        if len(self.calls) > 200:\n            raise SystemExit("more than 200 requests: does this ever stop?")\n        if self.answer is None:\n            raise kinds["ConnectionError"]("this page has no network")\n        result = self.answer(url, dict(params or {}))\n        if isinstance(result, Exception):\n            raise result\n        return result\n    def get(self, url, params=None, **more):\n        return self.request("GET", url, params, **more)\n    def close(self):\n        pass\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module in (requests, errors):\n    module.__dict__.update(kinds)\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\nrequests.exceptions, requests.Session, requests.session, requests.Response = errors, Session, Session, Response\nrequests.get = lambda url, **more: Session().get(url, **more)\nwaits = requests.waits = []\ntime.sleep = waits.append\n')
def test_the_posts_of_one_user():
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
    PlaceholderClient = find("PlaceholderClient", "placeholder")
    posts = [{"id": i, "userId": 1 + i % 2, "title": f"t{i}", "body": "b"} for i in range(1, 7)]
    def answer(url, params):
        params = {**dict(parse_qsl(urlsplit(url).query)), **params}
        if "/users/" in url:
            params["userId"] = url.split("/users/")[1].split("/")[0]
        return requests.Response(200, [p for p in posts if "userId" not in params or str(p["userId"]) == str(params["userId"])])
    session = requests.Session(answer)
    got = list(PlaceholderClient(session=session).posts_by(2))
    assert [getattr(p, "id", p) for p in got] == [1, 3, 5], f"posts_by(2) should give Post objects for the posts 1, 3 and 5 of user 2, but it gave {got!r}"
    assert all(p.user_id == 2 for p in got), "posts_by(2) gave posts of another user"


@case('Errors are raised', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, time, types\n__name__ = "requests"\nclass RequestException(IOError):\n    def __init__(self, *args, response=None, request=None):\n        super().__init__(*args)\n        self.response = response\nkinds = {"RequestException": RequestException}\nfor name, base in [("HTTPError", "RequestException"), ("ConnectionError", "RequestException"), ("Timeout", "RequestException"), ("ConnectTimeout", "Timeout"), ("ReadTimeout", "Timeout"), ("JSONDecodeError", "RequestException"), ("TooManyRedirects", "RequestException")]:\n    kinds[name] = type(name, (kinds[base],), {"__module__": "requests"})\nrequests, errors = types.ModuleType("requests"), types.ModuleType("requests.exceptions")\nclass Response:\n    def __init__(self, status, data, url="https://api.test"):\n        self.status_code, self.data, self.url, self.ok = status, data, url, status < 400\n        self.reason, self.headers, self.text = "fake", {}, str(data)\n    def json(self):\n        return self.data\n    def raise_for_status(self):\n        if not self.ok:\n            raise kinds["HTTPError"](f"{self.status_code} for {self.url}", response=self)\nclass Session:\n    """answer(url, params) gives a Response or an exception to raise; every call is written down."""\n    def __init__(self, answer=None):\n        self.answer, self.calls, self.headers = answer, [], {}\n    def request(self, method, url, params=None, timeout=None, **more):\n        self.calls.append(types.SimpleNamespace(method=method.upper(), url=url, params=dict(params or {}), timeout=timeout))\n        if len(self.calls) > 200:\n            raise SystemExit("more than 200 requests: does this ever stop?")\n        if self.answer is None:\n            raise kinds["ConnectionError"]("this page has no network")\n        result = self.answer(url, dict(params or {}))\n        if isinstance(result, Exception):\n            raise result\n        return result\n    def get(self, url, params=None, **more):\n        return self.request("GET", url, params, **more)\n    def close(self):\n        pass\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\nfor module in (requests, errors):\n    module.__dict__.update(kinds)\n    module.__fake__ = True\n    sys.modules[module.__name__] = module\nrequests.exceptions, requests.Session, requests.session, requests.Response = errors, Session, Session, Response\nrequests.get = lambda url, **more: Session().get(url, **more)\nwaits = requests.waits = []\ntime.sleep = waits.append\n')
def test_errors_are_raised():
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
    PlaceholderClient = find("PlaceholderClient", "placeholder")
    for status in (404, 500):
        session = requests.Session(lambda url, params: requests.Response(status, {}))
        try:
            got = PlaceholderClient(session=session).post(999)
        except (KeyError, TypeError) as error:
            raise AssertionError(f"with status {status}, post(999) should stop with an error about the answer, but it went on to read the data: {type(error).__name__}: {error}") from None
        except Exception:
            continue
        raise AssertionError(f"with status {status}, post(999) should raise an error, but it returned {got!r}")
