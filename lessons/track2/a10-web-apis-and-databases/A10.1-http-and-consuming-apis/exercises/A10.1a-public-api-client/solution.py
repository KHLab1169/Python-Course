"""Reliable client for a public JSON API (https://jsonplaceholder.typicode.com).

Offline self-test:  python client.py
Against the real API:  python client.py --live
"""
import sys
import time

import requests

BASE = "https://jsonplaceholder.typicode.com"
RETRY_STATUSES = {429, 500, 502, 503, 504}


class APIError(Exception):
    pass


def get_json(session, url, params=None, *, retries=3, backoff=0.5, timeout=5):
    """GET a URL and return parsed JSON, retrying transient failures."""
    error = None
    for attempt in range(retries + 1):
        try:
            r = session.get(url, params=params, timeout=timeout)
        except (requests.ConnectionError, requests.Timeout) as exc:
            error = exc
        else:
            if r.status_code not in RETRY_STATUSES:
                if not r.ok:  # 4xx: our fault, retrying will not help
                    raise APIError(f"HTTP {r.status_code} for {r.url}")
                return r.json()
            error = APIError(f"HTTP {r.status_code} for {r.url}")
        if attempt < retries:
            time.sleep(backoff * 2 ** attempt)  # 0.5 s, 1 s, 2 s ...
    raise APIError(f"gave up after {retries + 1} attempts") from error


def fetch_all(session, path, *, page_size=20, backoff=0.5, **filters):
    """Yield every item from a paginated endpoint, one page at a time."""
    page = 1
    while True:
        params = {"_page": page, "_limit": page_size, **filters}
        batch = get_json(session, BASE + path, params, backoff=backoff)
        yield from batch
        if len(batch) < page_size:
            return
        page += 1


# ---- offline test doubles ----
class FakeResponse:
    def __init__(self, status, data=None):
        self.status_code, self.ok, self.url, self._data = status, status < 400, "fake://", data

    def json(self):
        return self._data


class FakeSession:
    """Fails the first `fail_first` calls with 503, then serves pages of `items`."""

    def __init__(self, items, fail_first=0, status=200):
        self.items, self.fail_first, self.status, self.calls = items, fail_first, status, 0

    def get(self, url, params=None, timeout=None):
        assert timeout is not None, "every request needs a timeout"
        self.calls += 1
        if self.calls <= self.fail_first:
            return FakeResponse(503)
        if self.status != 200:
            return FakeResponse(self.status)
        start = (params["_page"] - 1) * params["_limit"]
        return FakeResponse(200, self.items[start:start + params["_limit"]])


if __name__ == "__main__":
    if "--live" in sys.argv:
        with requests.Session() as s:
            posts = list(fetch_all(s, "/posts", userId=1))
            print(len(posts), "posts by user 1; first title:", posts[0]["title"])
    else:
        fake = FakeSession([{"id": i} for i in range(1, 46)], fail_first=2)
        items = list(fetch_all(fake, "/posts", page_size=20, backoff=0))
        assert [i["id"] for i in items] == list(range(1, 46))
        assert fake.calls == 2 + 3  # two retried failures, then pages of 20, 20, 5

        try:
            get_json(FakeSession([], status=404), BASE + "/nope", backoff=0)
        except APIError as e:
            print("404 fails fast:", e)

        always_down = FakeSession([], fail_first=99)
        try:
            get_json(always_down, BASE + "/posts", retries=3, backoff=0)
        except APIError as e:
            print("503 forever:", e, "after", always_down.calls, "calls")
        print("all client checks passed")
