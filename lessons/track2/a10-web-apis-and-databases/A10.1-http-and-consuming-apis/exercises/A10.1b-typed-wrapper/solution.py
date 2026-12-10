"""Typed wrapper around jsonplaceholder with mock-based tests.  Run: python placeholder.py"""
from dataclasses import dataclass
from unittest.mock import Mock

import requests


@dataclass(frozen=True)
class Post:
    id: int
    user_id: int
    title: str
    body: str

    @classmethod
    def from_json(cls, d: dict) -> "Post":
        return cls(id=d["id"], user_id=d["userId"], title=d["title"], body=d["body"])


class NotFound(Exception):
    pass


class PlaceholderClient:
    def __init__(self, base_url: str = "https://jsonplaceholder.typicode.com",
                 session: requests.Session | None = None, timeout: float = 5.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        self.timeout = timeout

    def _get(self, path: str, **params):
        r = self.session.get(f"{self.base_url}{path}", params=params or None, timeout=self.timeout)
        if r.status_code == 404:
            raise NotFound(path)
        r.raise_for_status()
        return r.json()

    def post(self, post_id: int) -> Post:
        return Post.from_json(self._get(f"/posts/{post_id}"))

    def posts_by(self, user_id: int) -> list[Post]:
        return [Post.from_json(d) for d in self._get("/posts", userId=user_id)]


# ---------------- tests (also run by pytest if you save them in test_*.py) ----------------
RAW = {"id": 7, "userId": 1, "title": "t", "body": "b"}


def fake_session(status=200, payload=None):
    session = Mock()
    session.get.return_value = Mock(status_code=status, json=Mock(return_value=payload))
    return session


def test_post_returns_typed_object():
    session = fake_session(payload=RAW)
    post = PlaceholderClient(session=session).post(7)
    assert post == Post(id=7, user_id=1, title="t", body="b")
    session.get.assert_called_once_with(
        "https://jsonplaceholder.typicode.com/posts/7", params=None, timeout=5.0)


def test_posts_by_sends_filter():
    session = fake_session(payload=[RAW, {**RAW, "id": 8}])
    posts = PlaceholderClient(session=session, timeout=2).posts_by(1)
    assert [p.id for p in posts] == [7, 8]
    assert session.get.call_args.kwargs == {"params": {"userId": 1}, "timeout": 2}


def test_404_raises_not_found():
    client = PlaceholderClient(session=fake_session(status=404))
    try:
        client.post(999)
    except NotFound as e:
        assert str(e) == "/posts/999"
    else:
        raise AssertionError("expected NotFound")


def test_server_error_propagates():
    session = fake_session(status=500)
    session.get.return_value.raise_for_status.side_effect = requests.HTTPError("500")
    try:
        PlaceholderClient(session=session).post(1)
    except requests.HTTPError:
        pass
    else:
        raise AssertionError("expected HTTPError")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("passed", name)
