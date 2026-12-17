"""Hidden tests for exercise P4.3b, "Your touch".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Keywords, in any case', setup='DEFAULT = b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Story 14</title><link>https://example.com/0</link><pubDate>14 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 13</title><link>https://example.com/1</link><pubDate>13 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 12</title><link>https://example.com/2</link><pubDate>12 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 11</title><link>https://example.com/3</link><pubDate>11 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 10</title><link>https://example.com/4</link><pubDate>10 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 9</title><link>https://example.com/5</link><pubDate>09 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 8</title><link>https://example.com/6</link><pubDate>08 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 7</title><link>https://example.com/7</link><pubDate>07 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 6</title><link>https://example.com/8</link><pubDate>06 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 5</title><link>https://example.com/9</link><pubDate>05 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 4</title><link>https://example.com/10</link><pubDate>04 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 3</title><link>https://example.com/11</link><pubDate>03 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 2</title><link>https://example.com/12</link><pubDate>02 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 1</title><link>https://example.com/13</link><pubDate>01 Oct 2026 09:00:00 GMT</pubDate></item></channel></rss>\'\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"city.xml": b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Tea &lt;b&gt; &amp; cake</title><link>https://example.com/0</link><pubDate>Fri, 30 Oct 2026 14:00:00 GMT</pubDate></item><item><title>New bike lanes</title><link>https://example.com/1</link><pubDate>Thu, 29 Oct 2026 10:00:00 GMT</pubDate></item></channel></rss>\',\n    "down.xml": urllib.error.URLError("connection refused"), "slow.xml": TimeoutError("timed out"),\n    "broken.xml": b"<rss><channel><title>Oops", "bug.xml": RuntimeError("a bug")})\nwith open("news_agent.py", "w", encoding="utf-8") as f:\n    f.write(\'# --- news_agent.py ---\\nimport html\\nimport sys\\nimport xml.etree.ElementTree as ET\\nfrom urllib.error import URLError\\nfrom urllib.request import Request, urlopen\\n\\n\\nclass NewsItem:\\n    def __init__(self, title, link, source, date=None):\\n        self.title, self.link, self.source, self.date = title, link, source, date\\n\\n    def __str__(self):\\n        return f"[{self.source}] {self.title}"\\n\\n\\nclass RSSSource:\\n    """Knows how to get NewsItems from one RSS feed."""\\n\\n    def __init__(self, url, name):\\n        self.url, self.name = url, name\\n\\n    def get_items(self):\\n        try:\\n            request = Request(self.url, headers={"User-Agent": "news-agent"})\\n            with urlopen(request, timeout=10) as response:\\n                root = ET.fromstring(response.read())\\n        except (URLError, TimeoutError, ET.ParseError) as error:\\n            print(f"Skipping {self.name}: {error}", file=sys.stderr)\\n            return []\\n        return [NewsItem(i.findtext("title"), i.findtext("link"), self.name,\\n                         i.findtext("pubDate"))\\n                for i in root.iter("item")]\\n\\n\\nclass PlainDestination:\\n    """Prints headlines in the terminal."""\\n\\n    def receive_items(self, items):\\n        for item in items:\\n            print(item)\\n\\n\\nclass HTMLDestination:\\n    """Writes headlines to an HTML file."""\\n\\n    def __init__(self, filename):\\n        self.filename = filename\\n\\n    def receive_items(self, items):\\n        rows = [f\\\'<li><a href="{html.escape(i.link or "#")}">{html.escape(i.title)}</a>\\\'\\n                f" <small>{html.escape(i.source)}</small></li>" for i in items]\\n        page = ("<!DOCTYPE html><html><head><meta charset=\\\'utf-8\\\'><title>Today\\\'s news</title>"\\n                "</head><body><h1>Today\\\'s news</h1><ul>\\\\n" + "\\\\n".join(rows) + "\\\\n</ul></body></html>")\\n        with open(self.filename, "w", encoding="utf-8") as f:\\n            f.write(page)\\n        print(f"Wrote {len(items)} headlines to {self.filename}")\\n\\n\\nclass NewsAgent:\\n    """Collects items from every source and gives them to every destination."""\\n\\n    def __init__(self):\\n        self.sources, self.destinations = [], []\\n\\n    def add_source(self, source):\\n        self.sources.append(source)\\n\\n    def add_destination(self, destination):\\n        self.destinations.append(destination)\\n\\n    def collect(self):\\n        items = []\\n        for source in self.sources:\\n            items.extend(source.get_items())\\n        return items\\n\\n    def distribute(self):\\n        items = self.collect()\\n        for destination in self.destinations:\\n            destination.receive_items(items)\\n\\n\\nif __name__ == "__main__":\\n    agent = NewsAgent()\\n    if "--demo" in sys.argv:\\n        import demo_server\\n        base = demo_server.start()\\n        agent.add_source(RSSSource(base + "city.xml", "City"))\\n        agent.add_source(RSSSource(base + "tech.xml", "Tech"))\\n    else:\\n        agent.add_source(RSSSource("https://feeds.bbci.co.uk/news/rss.xml", "BBC"))\\n        agent.add_source(RSSSource("https://blog.python.org/feeds/posts/default?alt=rss", "Python Insider"))\\n    agent.add_destination(PlainDestination())\\n    agent.add_destination(HTMLDestination("news.html"))\\n    agent.distribute()\\n\')\n')
def test_keywords_in_any_case():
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

    FilteredNewsAgent = pick("FilteredNewsAgent", "your program")
    from news_agent import NewsItem
    ITEMS = [("Old python news", "Mon, 05 Oct 2026 09:00:00 GMT"), ("python undated", None), ("Bike lanes", "Sat, 31 Oct 2026 09:00:00 GMT"),
             ("Learn PYTHON", "Fri, 30 Oct 2026 23:00:00 +0900"), ("Montreal snow", "Fri, 30 Oct 2026 20:00:00 -0400")]
    class Feed:
        def get_items(self):
            return [NewsItem(title, "https://example.com/", "Test", date) for title, date in ITEMS]
    class Listener:
        def receive_items(self, items):
            self.items = list(items)
    def titles(keywords):
        agent, listener = FilteredNewsAgent(keywords), Listener()
        agent.add_source(Feed())
        agent.add_destination(listener)
        agent.distribute()
        return [i.title for i in listener.items]

    got = titles(["python", "MONTREAL"])
    assert sorted(got) == ["Learn PYTHON", "Montreal snow", "Old python news", "python undated"], f"The keywords 'python' and 'MONTREAL' kept {got}"


@case('Newest first, undated last', setup='DEFAULT = b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Story 14</title><link>https://example.com/0</link><pubDate>14 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 13</title><link>https://example.com/1</link><pubDate>13 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 12</title><link>https://example.com/2</link><pubDate>12 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 11</title><link>https://example.com/3</link><pubDate>11 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 10</title><link>https://example.com/4</link><pubDate>10 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 9</title><link>https://example.com/5</link><pubDate>09 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 8</title><link>https://example.com/6</link><pubDate>08 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 7</title><link>https://example.com/7</link><pubDate>07 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 6</title><link>https://example.com/8</link><pubDate>06 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 5</title><link>https://example.com/9</link><pubDate>05 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 4</title><link>https://example.com/10</link><pubDate>04 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 3</title><link>https://example.com/11</link><pubDate>03 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 2</title><link>https://example.com/12</link><pubDate>02 Oct 2026 09:00:00 GMT</pubDate></item><item><title>Story 1</title><link>https://example.com/13</link><pubDate>01 Oct 2026 09:00:00 GMT</pubDate></item></channel></rss>\'\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"city.xml": b\'<?xml version="1.0"?><rss version="2.0"><channel><title>Feed</title><item><title>Tea &lt;b&gt; &amp; cake</title><link>https://example.com/0</link><pubDate>Fri, 30 Oct 2026 14:00:00 GMT</pubDate></item><item><title>New bike lanes</title><link>https://example.com/1</link><pubDate>Thu, 29 Oct 2026 10:00:00 GMT</pubDate></item></channel></rss>\',\n    "down.xml": urllib.error.URLError("connection refused"), "slow.xml": TimeoutError("timed out"),\n    "broken.xml": b"<rss><channel><title>Oops", "bug.xml": RuntimeError("a bug")})\nwith open("news_agent.py", "w", encoding="utf-8") as f:\n    f.write(\'# --- news_agent.py ---\\nimport html\\nimport sys\\nimport xml.etree.ElementTree as ET\\nfrom urllib.error import URLError\\nfrom urllib.request import Request, urlopen\\n\\n\\nclass NewsItem:\\n    def __init__(self, title, link, source, date=None):\\n        self.title, self.link, self.source, self.date = title, link, source, date\\n\\n    def __str__(self):\\n        return f"[{self.source}] {self.title}"\\n\\n\\nclass RSSSource:\\n    """Knows how to get NewsItems from one RSS feed."""\\n\\n    def __init__(self, url, name):\\n        self.url, self.name = url, name\\n\\n    def get_items(self):\\n        try:\\n            request = Request(self.url, headers={"User-Agent": "news-agent"})\\n            with urlopen(request, timeout=10) as response:\\n                root = ET.fromstring(response.read())\\n        except (URLError, TimeoutError, ET.ParseError) as error:\\n            print(f"Skipping {self.name}: {error}", file=sys.stderr)\\n            return []\\n        return [NewsItem(i.findtext("title"), i.findtext("link"), self.name,\\n                         i.findtext("pubDate"))\\n                for i in root.iter("item")]\\n\\n\\nclass PlainDestination:\\n    """Prints headlines in the terminal."""\\n\\n    def receive_items(self, items):\\n        for item in items:\\n            print(item)\\n\\n\\nclass HTMLDestination:\\n    """Writes headlines to an HTML file."""\\n\\n    def __init__(self, filename):\\n        self.filename = filename\\n\\n    def receive_items(self, items):\\n        rows = [f\\\'<li><a href="{html.escape(i.link or "#")}">{html.escape(i.title)}</a>\\\'\\n                f" <small>{html.escape(i.source)}</small></li>" for i in items]\\n        page = ("<!DOCTYPE html><html><head><meta charset=\\\'utf-8\\\'><title>Today\\\'s news</title>"\\n                "</head><body><h1>Today\\\'s news</h1><ul>\\\\n" + "\\\\n".join(rows) + "\\\\n</ul></body></html>")\\n        with open(self.filename, "w", encoding="utf-8") as f:\\n            f.write(page)\\n        print(f"Wrote {len(items)} headlines to {self.filename}")\\n\\n\\nclass NewsAgent:\\n    """Collects items from every source and gives them to every destination."""\\n\\n    def __init__(self):\\n        self.sources, self.destinations = [], []\\n\\n    def add_source(self, source):\\n        self.sources.append(source)\\n\\n    def add_destination(self, destination):\\n        self.destinations.append(destination)\\n\\n    def collect(self):\\n        items = []\\n        for source in self.sources:\\n            items.extend(source.get_items())\\n        return items\\n\\n    def distribute(self):\\n        items = self.collect()\\n        for destination in self.destinations:\\n            destination.receive_items(items)\\n\\n\\nif __name__ == "__main__":\\n    agent = NewsAgent()\\n    if "--demo" in sys.argv:\\n        import demo_server\\n        base = demo_server.start()\\n        agent.add_source(RSSSource(base + "city.xml", "City"))\\n        agent.add_source(RSSSource(base + "tech.xml", "Tech"))\\n    else:\\n        agent.add_source(RSSSource("https://feeds.bbci.co.uk/news/rss.xml", "BBC"))\\n        agent.add_source(RSSSource("https://blog.python.org/feeds/posts/default?alt=rss", "Python Insider"))\\n    agent.add_destination(PlainDestination())\\n    agent.add_destination(HTMLDestination("news.html"))\\n    agent.distribute()\\n\')\n')
def test_newest_first_undated_last():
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

    FilteredNewsAgent = pick("FilteredNewsAgent", "your program")
    from news_agent import NewsItem
    ITEMS = [("Old python news", "Mon, 05 Oct 2026 09:00:00 GMT"), ("python undated", None), ("Bike lanes", "Sat, 31 Oct 2026 09:00:00 GMT"),
             ("Learn PYTHON", "Fri, 30 Oct 2026 23:00:00 +0900"), ("Montreal snow", "Fri, 30 Oct 2026 20:00:00 -0400")]
    class Feed:
        def get_items(self):
            return [NewsItem(title, "https://example.com/", "Test", date) for title, date in ITEMS]
    class Listener:
        def receive_items(self, items):
            self.items = list(items)
    def titles(keywords):
        agent, listener = FilteredNewsAgent(keywords), Listener()
        agent.add_source(Feed())
        agent.add_destination(listener)
        agent.distribute()
        return [i.title for i in listener.items]

    got = titles(["python", "montreal"])
    assert got == ["Montreal snow", "Learn PYTHON", "Old python news", "python undated"], f"The order was {got}. Compare real dates, time zones included, and put items without a date last"
