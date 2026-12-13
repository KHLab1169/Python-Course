class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email               # goes through the setter below

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        value = value.strip().lower()
        if "@" not in value:
            raise ValueError(f"not an email address: {value!r}")
        self._email = value

    @property
    def handle(self):                    # computed, no setter: read-only
        return self._email.split("@")[0]


u = User("Noor", "  Noor@Example.COM ")
print(u.email, u.handle)
try:
    u.email = "nope"
except ValueError as e:
    print("ValueError:", e)
try:
    u.handle = "x"
except AttributeError as e:
    print("AttributeError:", e)
print(u.__dict__)