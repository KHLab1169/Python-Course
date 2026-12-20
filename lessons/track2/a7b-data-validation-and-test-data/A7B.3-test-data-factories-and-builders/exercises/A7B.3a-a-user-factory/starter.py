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


def make_user(**overrides):
    return User(id=1, name="user1", email="user1@example.com", age=30, role="member")
