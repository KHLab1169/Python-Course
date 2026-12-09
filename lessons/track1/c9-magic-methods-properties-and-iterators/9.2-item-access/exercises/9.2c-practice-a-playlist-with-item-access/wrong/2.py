class Playlist:
    def __init__(self, titles):
        self._titles = list(titles)
    def __len__(self):
        return len(self._titles)
    def __getitem__(self, i):
        return self._titles[i]
    def __setitem__(self, i, t):
        self._titles[i] = t
    def __delitem__(self, i):
        del self._titles[i]
