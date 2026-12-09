class Playlist:
    def __init__(self, *songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        return self._songs[index]          # lists already handle ints and slices

    def __setitem__(self, index, song):
        self._songs[index] = song.title()  # store titles neatly

    def __delitem__(self, index):
        del self._songs[index]

mix = Playlist("Blue Monday", "Heroes", "Halo")
mix[1] = "wonderwall"
del mix[0]
print(len(mix), mix[0], mix[-1], mix[0:2])
print("Halo" in mix)
for song in mix:
    print("-", song)