class Playlist:
    """A list of song titles with list-like access."""

    def __init__(self, titles):
        self._titles = list(titles)

    def __len__(self):
        return len(self._titles)

    def __getitem__(self, index):
        return self._titles[index]

    def __setitem__(self, index, title):
        if not isinstance(title, str):
            raise TypeError("titles must be strings")
        self._titles[index] = title

    def __delitem__(self, index):
        del self._titles[index]
