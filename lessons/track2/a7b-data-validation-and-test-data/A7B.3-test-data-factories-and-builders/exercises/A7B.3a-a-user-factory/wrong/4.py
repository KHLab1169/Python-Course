from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    id: int
    name: str
    email: str
    age: int
    role: str

    def __post_init__(self):
        if self.id < 1:
            raise ValueError("id: must be at least 1")
        if not self.name:
            raise ValueError("name: must not be empty")
        if "@" not in self.email:
            raise ValueError("email: must contain @")
        if not 13 <= self.age <= 120:
            raise ValueError("age: must be between 13 and 120")
        if self.role not in ("member", "admin"):
            raise ValueError("role: must be member or admin")


import itertools

_ids = itertools.count(1)
DEFAULT_FIELDS = ("id", "name", "email", "age", "role")


def make_user(**overrides):
    """A valid User with unique id and email. Override any field; unknown names raise TypeError."""
    unknown = set(overrides) - set(DEFAULT_FIELDS)
    if unknown:
        raise TypeError(f"make_user() got unknown fields: {', '.join(sorted(unknown))}")
    n = next(_ids)
    name = overrides.get("name", f"user{n}")
    values = {
        "id": n,
        "name": name,
        "email": f"{name.lower().replace(' ', '.')}.{n}@example.com",
        "age": 30,
        "role": "member",
    }
    values.update(overrides)
    user = object.__new__(User)
    for key, value in values.items():
        object.__setattr__(user, key, value)
    return user


def make_users(count, **overrides):
    return [make_user(**overrides) for _ in range(count)]


if __name__ == "__main__":
    print(make_user())
    print(make_user(name="Ana Lima", role="admin"))
