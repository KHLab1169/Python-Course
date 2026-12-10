from unittest.mock import Mock


class FakeRepo:                          # a fake: a real, simple implementation
    def __init__(self):
        self.rows = {}
    def save(self, key, value):
        self.rows[key] = value
    def get(self, key):
        return self.rows.get(key)


def register(repo, mailer, email):
    if repo.get(email):
        return "already registered"
    repo.save(email, {"email": email})
    mailer.send(email, "Welcome!")
    return "ok"


def fresh_repo():                        # what a pytest fixture would provide for each test
    repo = FakeRepo()
    repo.save("old@example.com", {"email": "old@example.com"})
    return repo


repo, mailer = fresh_repo(), Mock()
print(register(repo, mailer, "ada@example.com"), "| stored:", repo.get("ada@example.com") is not None)
mailer.send.assert_called_once_with("ada@example.com", "Welcome!")
print("mock recorded:", mailer.send.call_args)
print(register(fresh_repo(), Mock(), "old@example.com"))