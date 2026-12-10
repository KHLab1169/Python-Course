class Playlist:
    def __init__(self, *songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        return self._songs[index]

    def __setitem__(self, index, song):
        self._songs[index] = song

    def __delitem__(self, index):
        del self._songs[index]


mix = Playlist("Intro", "Song A", "Song B")
print(len(mix), mix[0], mix[-1])
mix[1] = "Song A (live)"
del mix[0]
print(len(mix), mix[0])
for song in mix:
    print("-", song)