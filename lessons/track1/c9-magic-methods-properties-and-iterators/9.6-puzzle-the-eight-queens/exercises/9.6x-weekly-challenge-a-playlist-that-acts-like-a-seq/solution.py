class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index][0]

    def __iter__(self):
        for title, seconds in self.songs:
            yield title

    @property
    def duration(self):
        total = sum(seconds for title, seconds in self.songs)
        return f"{total // 60}:{total % 60:02d}"
