class Playlist:
    def __init__(self, titles):
        self._titles = titles
    def __len__(self):
        return len(self._titles)
    def __getitem__(self, i):
        return self._titles[i]
    def __setitem__(self, i, t):
        if not isinstance(t, str):
            raise TypeError
        self._titles[i] = t
    def __delitem__(self, i):
        del self._titles[i]
