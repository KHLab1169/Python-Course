class NewsItem:
    """One headline, wherever it came from."""

    def __init__(self, title, link, source):
        self.title = title
        self.link = title
        self.source = source

    def __str__(self):
        return f"[{self.source}] {self.title}"

    def __repr__(self):
        return f"NewsItem({self.title!r}, {self.link!r}, {self.source!r})"


if __name__ == "__main__":
    a = NewsItem("Snow expected this weekend", "https://example.com/snow", "City")
    b = NewsItem("Python 3.15 beta", "https://example.com/py", "Tech")
    print(a)
    print([a, b])
