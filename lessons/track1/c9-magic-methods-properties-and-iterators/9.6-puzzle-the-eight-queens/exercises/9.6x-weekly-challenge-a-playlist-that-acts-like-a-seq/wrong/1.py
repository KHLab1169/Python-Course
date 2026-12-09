class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)
    def __len__(self):
        return len(self.songs)
    def __getitem__(self, i):
        return self.songs[i][0]
    def __iter__(self):
        for t, s in self.songs:
            yield t
    @property
    def duration(self):
        total = sum(s for t, s in self.songs)
        return f"{total // 60}:{total % 60}"
