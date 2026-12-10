from typing import Literal, NotRequired, TypedDict

Mode = Literal["draft", "publish"]


class Author(TypedDict):
    id: int
    name: str


class Article(TypedDict):
    title: str
    body: str
    author: Author
    tags: list[str]
    summary: NotRequired[str]


def render(article: Article, mode: Mode) -> str:
    banner = "[DRAFT] " if mode == "draft" else ""
    summary = article.get("summary", article["body"][:20])
    tags = ", ".join(article["tags"]) or "none"
    author = article["author"]["name"]
    return f"{banner}{article['title']} by {author}: {summary} ({tags})"


if __name__ == "__main__":
    post: Article = {
        "title": "Typing JSON",
        "body": "TypedDict describes dictionaries with fixed keys.",
        "author": {"id": 7, "name": "Ada"},
        "tags": ["python", "typing"],
    }
    print(render(post, "draft"))
    print(render(post, "publish"))
    # render(post, "archive")  -> mypy: Argument 2 has incompatible type
    # post["autor"]            -> mypy: TypedDict "Article" has no key "autor"
