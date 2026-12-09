class ChatRoom:
    """Who receives which line; the server only moves the bytes."""

    def __init__(self):
        self.members = set()

    def _to_others(self, sender, line):
        return {m: [line] for m in self.members if m != sender}

    def join(self, name):
        if name in self.members:
            raise ValueError(f"{name} is already here")
        others = sorted(self.members)
        self.members.add(name)
        out = self._to_others(name, f"* {name} joined")
        out[name] = [f"Welcome, {name}. Here: {', '.join(others) or 'nobody else'}"]
        return out

    def say(self, name, text):
        if name not in self.members:
            raise KeyError(name)
        if text.startswith("/who"):
            return {name: ["Here: " + ", ".join(sorted(self.members))]}
        return self._to_others(name, f"{name}: {text}")

    def leave(self, name):
        self.members.remove(name)
        return self._to_others(name, f"* {name} left")
