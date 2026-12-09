class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)
        self.it = iter([t for t, s in self.songs])
    def __len__(self):
        return len(self.songs)
    def __getitem__(self, i):
        return self.songs[i][0]
    def __iter__(self):
        return self.it
    @property
    def duration(self):
        total = sum(s for t, s in self.songs)
        return f"{total // 60}:{total % 60:02d}"
