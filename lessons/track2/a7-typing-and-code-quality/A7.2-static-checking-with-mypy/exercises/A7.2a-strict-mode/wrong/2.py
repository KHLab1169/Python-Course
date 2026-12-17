# Before: mypy --strict reports 3 errors, and hides 2 real bugs.
#   def load_config(path):             error: missing a type annotation
#       return json.load(open(path))   bug: Any leaks out, file never closed
#   def find_user(users, name):        error: missing a type annotation
#       for u in users: ...            bug: falls off the end, returning None
#   find_user(users, "ada")["email"]   error: call to untyped function
# Once annotated, mypy also reports: Value of type "User | None" is not indexable.

import json
from dataclasses import dataclass
from pathlib import Path
from typing import TypedDict


class User(TypedDict):
    name: str
    email: str


@dataclass(frozen=True)
class Config:
    host: str
    port: int


def load_config(path: Path) -> Config:
    raw = json.loads(path.read_text())  # type: ignore
    if not isinstance(raw, dict):
        raise ValueError("config must be a JSON object")
    host = raw.get("host", "localhost")
    port = raw.get("port", 8000)
    if not isinstance(host, str) or not isinstance(port, int):
        raise ValueError("host must be a string and port an integer")
    return Config(host, port)


def find_user(users: list[User], name: str) -> User | None:
    for user in users:
        if user["name"] == name:
            return user
    return None


if __name__ == "__main__":
    import tempfile

    path = Path(tempfile.gettempdir()) / "config.json"
    path.write_text('{"host": "0.0.0.0", "port": 9000}')
    print(load_config(path))

    users: list[User] = [{"name": "ada", "email": "ada@example.com"}]
    found = find_user(users, "ada")
    if found is not None:
        print(found["email"])
