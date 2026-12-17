"""Hidden tests for exercise P4.2a, "One feed".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The ten newest headlines', setup='DEFAULT = b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Story 14</title><link>https://example.com/0</link><pubDate>14 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 13</title><link>https://example.com/1</link><pubDate>13 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 12</title><link>https://example.com/2</link><pubDate>12 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 11</title><link>https://example.com/3</link><pubDate>11 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 10</title><link>https://example.com/4</link><pubDate>10 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 9</title><link>https://example.com/5</link><pubDate>09 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 8</title><link>https://example.com/6</link><pubDate>08 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 7</title><link>https://example.com/7</link><pubDate>07 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 6</title><link>https://example.com/8</link><pubDate>06 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 5</title><link>https://example.com/9</link><pubDate>05 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 4</title><link>https://example.com/10</link><pubDate>04 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 3</title><link>https://example.com/11</link><pubDate>03 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 2</title><link>https://example.com/12</link><pubDate>02 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 1</title><link>https://example.com/13</link><pubDate>01 Oct 2026 09:00:00 GMT</pubDate></item></channel></rss>\'\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"city.xml": b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Tea &lt;b&gt; &amp; cake</title><link>https://example.com/0</link><pubDate>Fri, 30 Oct 2026 14:00:00 GMT</pubDate></item><item><title>New bike lanes</title><link>https://example.com/1</link><pubDate>Thu, 29 Oct 2026 10:00:00 GMT</pubDate></item></channel></rss>\',\n    "down.xml": urllib.error.URLError("connection refused"), "slow.xml": TimeoutError("timed out"),\n    "broken.xml": b"<rss><channel><title>Oops", "bug.xml": RuntimeError("a bug")})\n')
def test_the_ten_newest_headlines():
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

    headlines = pick("headlines", "your program")

    got = list(headlines("https://example.com/tech.xml"))
    assert got == [f"Story {n}" for n in range(14, 4, -1)], f"The feed has 14 stories, newest first. headlines() gave {got}"


@case('A short feed', setup='DEFAULT = b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Story 14</title><link>https://example.com/0</link><pubDate>14 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 13</title><link>https://example.com/1</link><pubDate>13 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 12</title><link>https://example.com/2</link><pubDate>12 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 11</title><link>https://example.com/3</link><pubDate>11 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 10</title><link>https://example.com/4</link><pubDate>10 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 9</title><link>https://example.com/5</link><pubDate>09 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 8</title><link>https://example.com/6</link><pubDate>08 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 7</title><link>https://example.com/7</link><pubDate>07 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 6</title><link>https://example.com/8</link><pubDate>06 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 5</title><link>https://example.com/9</link><pubDate>05 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 4</title><link>https://example.com/10</link><pubDate>04 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 3</title><link>https://example.com/11</link><pubDate>03 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 2</title><link>https://example.com/12</link><pubDate>02 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 1</title><link>https://example.com/13</link><pubDate>01 Oct 2026 09:00:00 GMT</pubDate></item></channel></rss>\'\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"city.xml": b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Tea &lt;b&gt; &amp; cake</title><link>https://example.com/0</link><pubDate>Fri, 30 Oct 2026 14:00:00 GMT</pubDate></item><item><title>New bike lanes</title><link>https://example.com/1</link><pubDate>Thu, 29 Oct 2026 10:00:00 GMT</pubDate></item></channel></rss>\',\n    "down.xml": urllib.error.URLError("connection refused"), "slow.xml": TimeoutError("timed out"),\n    "broken.xml": b"<rss><channel><title>Oops", "bug.xml": RuntimeError("a bug")})\n')
def test_a_short_feed():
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

    headlines = pick("headlines", "your program")

    got = list(headlines("https://example.com/city.xml"))
    assert got == ["Tea <b> & cake", "New bike lanes"], f"This feed has 2 items, but headlines() gave {got}"


@case('A time-out and a User-Agent', setup='DEFAULT = b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Story 14</title><link>https://example.com/0</link><pubDate>14 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 13</title><link>https://example.com/1</link><pubDate>13 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 12</title><link>https://example.com/2</link><pubDate>12 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 11</title><link>https://example.com/3</link><pubDate>11 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 10</title><link>https://example.com/4</link><pubDate>10 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 9</title><link>https://example.com/5</link><pubDate>09 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 8</title><link>https://example.com/6</link><pubDate>08 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 7</title><link>https://example.com/7</link><pubDate>07 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 6</title><link>https://example.com/8</link><pubDate>06 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 5</title><link>https://example.com/9</link><pubDate>05 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 4</title><link>https://example.com/10</link><pubDate>04 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 3</title><link>https://example.com/11</link><pubDate>03 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 2</title><link>https://example.com/12</link><pubDate>02 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 1</title><link>https://example.com/13</link><pubDate>01 Oct 2026 09:00:00 GMT</pubDate></item></channel></rss>\'\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"city.xml": b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Tea &lt;b&gt; &amp; cake</title><link>https://example.com/0</link><pubDate>Fri, 30 Oct 2026 14:00:00 GMT</pubDate></item><item><title>New bike lanes</title><link>https://example.com/1</link><pubDate>Thu, 29 Oct 2026 10:00:00 GMT</pubDate></item></channel></rss>\',\n    "down.xml": urllib.error.URLError("connection refused"), "slow.xml": TimeoutError("timed out"),\n    "broken.xml": b"<rss><channel><title>Oops", "bug.xml": RuntimeError("a bug")})\n')
def test_a_time_out_and_a_user_agent():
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

    headlines = pick("headlines", "your program")

    import urllib.request
    headlines("https://example.com/tech.xml")
    address, request, timeout = urllib.request.asked[-1]
    assert timeout, "Give urlopen a timeout, or a dead site makes the program wait for ever"
    assert getattr(request, "headers", {}).get("User-agent"), "Send a User-Agent header: pass urlopen a Request with headers={...}"
