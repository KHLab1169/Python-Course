class Playlist:
    def __init__(self, name, tracks=()):
        self.name, self._tracks = name, list(tracks)
    def __repr__(self):
        return f"Playlist({self.name!r}, {self._tracks!r})"
    def __len__(self):
        return len(self._tracks)
    def __getitem__(self, index):
        result = self._tracks[index]
        return Playlist(self.name, result) if isinstance(index, slice) else result
    def __contains__(self, track):
        return track.casefold() in (t.casefold() for t in self._tracks)

road = Playlist("Road trip", ["Africa", "Hey Jude", "Imagine", "Respect"])
print(len(road), road[0], road[-1], road[1:3])
print("imagine" in road, "Yesterday" in road, bool(Playlist("empty")))
for i, track in enumerate(road, 1):
    print(i, track, end="  ")
print()