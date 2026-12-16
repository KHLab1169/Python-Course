"""Hidden tests for exercise A15B.1a, "Clear a Bandit report".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Archives stay in their folder', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, types, urllib.request\n__name__ = "ssl"\nssl = types.ModuleType("ssl")\nssl.CERT_NONE, ssl.CERT_OPTIONAL, ssl.CERT_REQUIRED = 0, 1, 2\nclass SSLContext:\n    def __init__(self, *rest, checked=True):\n        self.verify_mode, self.check_hostname = (2, True) if checked else (0, False)\nclass SSLError(OSError):\n    pass\nssl.SSLContext, ssl.SSLError = SSLContext, SSLError\nssl.create_default_context = lambda *rest, **more: SSLContext()\nssl._create_unverified_context = lambda *rest, **more: SSLContext(checked=False)\nssl.__fake__ = True\nsys.modules["ssl"] = ssl\nclass Answer:\n    status = code = 200\n    def read(self, size=-1):\n        return b"the backup"\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\n    close = getcode = __exit__\nopened = urllib.request.opened = []\ndef urlopen(url, data=None, timeout=None, *, context=None, **more):\n    opened.append((url if isinstance(url, str) else url.full_url, context, timeout))\n    return Answer()\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nurllib.request.urlopen = urlopen\n')
def test_archives_stay_in_their_folder():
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

    import io, os, pathlib, tarfile
    restore = find("restore", "backup")
    def archive(path, *names):
        with tarfile.open(path, "w") as tar:
            for name in names:
                info = tarfile.TarInfo(name)
                info.size = 5
                tar.addfile(info, io.BytesIO(b"hello"))
    archive("good.tar", "notes/a.txt", "b.txt")
    os.mkdir("out")
    restore("good.tar", "out")
    got = sorted(str(p.relative_to("out")) for p in pathlib.Path("out").rglob("*.txt"))
    assert got == ["b.txt", "notes/a.txt"], f"restore should extract b.txt and notes/a.txt into the target folder, but it held {got}"
    for name, lands in [("../evil.txt", "evil.txt"), ("notes/../../evil.txt", "evil.txt"), ("../out-of-it/evil.txt", "out-of-it/evil.txt")]:
        archive("bad.tar", "fine.txt", name)
        try:
            restore("bad.tar", "out")
        except Exception:
            refused = True
        else:
            refused = False
        assert not os.path.exists(lands), f"an archive with a member called {name} wrote a file outside the target folder"
        assert refused, f"restore should refuse an archive with a member called {name} by raising an error"


@case('Download takes https only', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, types, urllib.request\n__name__ = "ssl"\nssl = types.ModuleType("ssl")\nssl.CERT_NONE, ssl.CERT_OPTIONAL, ssl.CERT_REQUIRED = 0, 1, 2\nclass SSLContext:\n    def __init__(self, *rest, checked=True):\n        self.verify_mode, self.check_hostname = (2, True) if checked else (0, False)\nclass SSLError(OSError):\n    pass\nssl.SSLContext, ssl.SSLError = SSLContext, SSLError\nssl.create_default_context = lambda *rest, **more: SSLContext()\nssl._create_unverified_context = lambda *rest, **more: SSLContext(checked=False)\nssl.__fake__ = True\nsys.modules["ssl"] = ssl\nclass Answer:\n    status = code = 200\n    def read(self, size=-1):\n        return b"the backup"\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\n    close = getcode = __exit__\nopened = urllib.request.opened = []\ndef urlopen(url, data=None, timeout=None, *, context=None, **more):\n    opened.append((url if isinstance(url, str) else url.full_url, context, timeout))\n    return Answer()\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nurllib.request.urlopen = urlopen\n')
def test_download_takes_https_only():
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

    import urllib.request
    download = find("download", "backup")
    opened = urllib.request.opened
    for url in ["file:///etc/passwd", "http://example.com/backup.tar", "ftp://example.com/x"]:
        try:
            download(url)
        except Exception:
            pass
        else:
            raise AssertionError(f"download({url!r}) should raise an error")
        assert not opened, f"download opened {url} before refusing it"
    got = download("https://example.com/backup.tar")
    assert got == b"the backup", f"download of an https address should return the bytes it read, but it returned {got!r}"
    context, timeout = opened[0][1:]
    assert context is None or (context.verify_mode and context.check_hostname), "download switches the certificate check off"
    assert timeout, "download opens the address without a timeout"


@case('SHA-256 and secret tokens', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, types, urllib.request\n__name__ = "ssl"\nssl = types.ModuleType("ssl")\nssl.CERT_NONE, ssl.CERT_OPTIONAL, ssl.CERT_REQUIRED = 0, 1, 2\nclass SSLContext:\n    def __init__(self, *rest, checked=True):\n        self.verify_mode, self.check_hostname = (2, True) if checked else (0, False)\nclass SSLError(OSError):\n    pass\nssl.SSLContext, ssl.SSLError = SSLContext, SSLError\nssl.create_default_context = lambda *rest, **more: SSLContext()\nssl._create_unverified_context = lambda *rest, **more: SSLContext(checked=False)\nssl.__fake__ = True\nsys.modules["ssl"] = ssl\nclass Answer:\n    status = code = 200\n    def read(self, size=-1):\n        return b"the backup"\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\n    close = getcode = __exit__\nopened = urllib.request.opened = []\ndef urlopen(url, data=None, timeout=None, *, context=None, **more):\n    opened.append((url if isinstance(url, str) else url.full_url, context, timeout))\n    return Answer()\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nurllib.request.urlopen = urlopen\n')
def test_sha_256_and_secret_tokens():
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

    import hashlib, random, re
    checksum, new_token = find("checksum", "backup"), find("new_token", "backup")
    got = checksum(b"oolong")
    assert got == hashlib.sha256(b"oolong").hexdigest(), f"checksum(b'oolong') isn't the SHA-256 of those bytes: it returned {got!r}"
    tokens = []
    for _ in range(2):
        random.seed(1)
        tokens.append(new_token())
    assert all(re.fullmatch("[0-9a-f]{32}", t) for t in tokens), f"new_token() should return 32 hex characters, but it returned {tokens[0]!r}"
    assert tokens[0] != tokens[1], "new_token() gives the same token twice when random is seeded, so it can be predicted: use secrets"


@case('Deleting is checked without assert', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, types, urllib.request\n__name__ = "ssl"\nssl = types.ModuleType("ssl")\nssl.CERT_NONE, ssl.CERT_OPTIONAL, ssl.CERT_REQUIRED = 0, 1, 2\nclass SSLContext:\n    def __init__(self, *rest, checked=True):\n        self.verify_mode, self.check_hostname = (2, True) if checked else (0, False)\nclass SSLError(OSError):\n    pass\nssl.SSLContext, ssl.SSLError = SSLContext, SSLError\nssl.create_default_context = lambda *rest, **more: SSLContext()\nssl._create_unverified_context = lambda *rest, **more: SSLContext(checked=False)\nssl.__fake__ = True\nsys.modules["ssl"] = ssl\nclass Answer:\n    status = code = 200\n    def read(self, size=-1):\n        return b"the backup"\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\n    close = getcode = __exit__\nopened = urllib.request.opened = []\ndef urlopen(url, data=None, timeout=None, *, context=None, **more):\n    opened.append((url if isinstance(url, str) else url.full_url, context, timeout))\n    return Answer()\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nurllib.request.urlopen = urlopen\n')
def test_deleting_is_checked_without_assert():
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

    def section(name):
        """The text of one file of the answer."""
        import re
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        return dict(zip(parts[1::2], parts[2::2])).get(name, code)

    import os, pathlib
    source = section("backup.py")
    optimised = {"__name__": "backup"}
    exec(compile(source, "backup.py", "exec", optimize=1), optimised)
    pathlib.Path("backups").mkdir(exist_ok=True)
    for where, delete_backup in [("", find("delete_backup", "backup")), (" under python -O", optimised["delete_backup"])]:
        for name in ["../keep.txt", "../backups-old/keep.txt"]:
            path = pathlib.Path("backups") / name
            path.parent.resolve().mkdir(exist_ok=True)
            path.resolve().write_text("important")
            try:
                delete_backup(name)
            except Exception:
                refused = True
            else:
                refused = False
            assert path.resolve().exists(), f"delete_backup({name!r}) deleted a file outside the backup folder{where}"
            assert refused, f"delete_backup({name!r}) should raise an error{where}"
        old = pathlib.Path("backups/old.tar")
        old.write_text("x")
        delete_backup("old.tar")
        assert not old.exists(), f"delete_backup('old.tar') should delete the backup{where}"


@case('Scratch files are made safely', setup='import sys\nfrom unittest.mock import MagicMock\nfor name in (\'pytest\', \'hypothesis\', \'requests\', \'httpx\'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sys, types, urllib.request\n__name__ = "ssl"\nssl = types.ModuleType("ssl")\nssl.CERT_NONE, ssl.CERT_OPTIONAL, ssl.CERT_REQUIRED = 0, 1, 2\nclass SSLContext:\n    def __init__(self, *rest, checked=True):\n        self.verify_mode, self.check_hostname = (2, True) if checked else (0, False)\nclass SSLError(OSError):\n    pass\nssl.SSLContext, ssl.SSLError = SSLContext, SSLError\nssl.create_default_context = lambda *rest, **more: SSLContext()\nssl._create_unverified_context = lambda *rest, **more: SSLContext(checked=False)\nssl.__fake__ = True\nsys.modules["ssl"] = ssl\nclass Answer:\n    status = code = 200\n    def read(self, size=-1):\n        return b"the backup"\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\n    close = getcode = __exit__\nopened = urllib.request.opened = []\ndef urlopen(url, data=None, timeout=None, *, context=None, **more):\n    opened.append((url if isinstance(url, str) else url.full_url, context, timeout))\n    return Answer()\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nurllib.request.urlopen = urlopen\n')
def test_scratch_files_are_made_safely():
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

    import os, tempfile
    scratch_file = find("scratch_file", "backup")
    def mktemp(*rest, **more):
        raise AssertionError("tempfile.mktemp only picks a name: another program can make the file first")
    tempfile.mktemp = mktemp
    first, second = scratch_file(), scratch_file()
    for path in (first, second):
        assert isinstance(path, (str, os.PathLike)) and os.path.isfile(path), f"scratch_file() should return the path of a file that exists, but it returned {path!r}"
    assert first != second, "scratch_file() returned the same path twice"
    for path in (first, second):
        os.remove(path)
