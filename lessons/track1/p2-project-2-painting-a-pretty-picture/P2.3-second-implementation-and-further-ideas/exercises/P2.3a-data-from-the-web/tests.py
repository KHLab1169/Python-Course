"""Hidden tests for exercise P2.3a, "Data from the web".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A good download is saved', setup='DEFAULT = b"2026-10-01,14.5\\n2026-10-02,13.0\\n"\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"down.csv": urllib.error.URLError("no route to host"), "slow.csv": TimeoutError("timed out")})\n')
def test_a_good_download_is_saved():
    from pathlib import Path
    got = fetch_csv("https://example.com/temps.csv", "copy.csv")
    assert str(got) == "copy.csv", f"fetch_csv should return the path of the copy, but it returned {got!r}"
    assert Path("copy.csv").read_text().split() == ["2026-10-01,14.5", "2026-10-02,13.0"], "The copy isn't what was downloaded"


@case('Offline, the old copy is used', setup='DEFAULT = b"2026-10-01,14.5\\n2026-10-02,13.0\\n"\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"down.csv": urllib.error.URLError("no route to host"), "slow.csv": TimeoutError("timed out")})\n')
def test_offline_the_old_copy_is_used():
    from pathlib import Path
    Path("copy.csv").write_text("2026-09-30,12.0\n")
    for address in ("https://example.com/down.csv", "https://example.com/slow.csv"):
        got = fetch_csv(address, "copy.csv")
        assert str(got) == "copy.csv" and Path("copy.csv").read_text() == "2026-09-30,12.0\n", "When the download fails, the saved copy should stay as it was"


@case('Offline without a copy', setup='DEFAULT = b"2026-10-01,14.5\\n2026-10-02,13.0\\n"\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"down.csv": urllib.error.URLError("no route to host"), "slow.csv": TimeoutError("timed out")})\n')
def test_offline_without_a_copy():
    try:
        fetch_csv("https://example.com/down.csv", "copy.csv")
    except SystemExit as stop:
        assert isinstance(stop.code, str) and stop.code, "Give sys.exit a message that says what went wrong"
    else:
        raise AssertionError("With no download and no saved copy, stop with sys.exit and a message")
