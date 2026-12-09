class FakePeer:
    """Stands in for the XML-RPC peer while the window is being built."""
    def __init__(self):
        self.network = {"recipe.txt": b"scones", "map.png": b"\x89PNG"}
        self.mine = []

    def fetch(self, name):
        if name in self.mine:
            return f"You already have {name}"
        if name not in self.network:
            return f"Nobody has {name}"
        self.mine.append(name)
        return f"Fetched {name} ({len(self.network[name])} bytes)"

peer = FakePeer()
for name in ["recipe.txt", "recipe.txt", "song.mp3"]:
    print(peer.fetch(name))
print("my files:", peer.mine)