class Announce:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"enter {self.name}")
        return self  # this is what "as x" binds to

    def __exit__(self, exc_type, exc, tb):
        print(f"exit {self.name}, exception: {exc_type.__name__ if exc_type else None}")
        return exc_type is KeyError  # True swallows the exception


with Announce("first") as a:
    print("inside", a.name)

with Announce("second"):
    raise KeyError("missing")

print("still running, the KeyError was suppressed")
