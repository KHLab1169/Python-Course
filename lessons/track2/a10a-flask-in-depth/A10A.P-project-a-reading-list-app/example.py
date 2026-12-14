# pip install pytest, then run: pytest -q
# --- shelf/__init__.py ---
# --- shelf/rules.py ---
STATUSES = ("reading", "to-read", "done")


def check_book(title, author, status, rating=""):
    """Check a submitted book. Returns (cleaned values, problems): problems maps a field to its message."""
    title, author, status, rating = title.strip(), author.strip(), status.strip(), rating.strip()
    problems = {}
    if not 1 <= len(title) <= 200:
        problems["title"] = "The title must be 1 to 200 characters."
    if not 1 <= len(author) <= 100:
        problems["author"] = "The author must be 1 to 100 characters."
    if status not in STATUSES:
        problems["status"] = "Choose reading, to read or done."
    stars = None
    if rating:
        if status != "done":
            problems["rating"] = "Only finished books can be rated."
        elif rating not in ("1", "2", "3", "4", "5"):
            problems["rating"] = "The rating must be a whole number from 1 to 5."
        else:
            stars = int(rating)
    return {"title": title, "author": author, "status": status, "rating": stars}, problems


def same_book(a_title, a_author, b_title, b_author):
    return (a_title.casefold(), a_author.casefold()) == (b_title.casefold(), b_author.casefold())
# --- test_rules.py ---
import pytest

from shelf.rules import check_book, same_book


def test_a_good_book_is_cleaned():
    values, problems = check_book("  Dune ", " Frank Herbert", "done", " 5 ")
    assert problems == {}
    assert values == {"title": "Dune", "author": "Frank Herbert", "status": "done", "rating": 5}


@pytest.mark.parametrize("status", ["reading", "to-read", "done"])
def test_every_status_without_a_rating(status):
    values, problems = check_book("Dune", "Frank Herbert", status)
    assert problems == {} and values["rating"] is None


@pytest.mark.parametrize(
    "title, author, field",
    [("", "Herbert", "title"), ("   ", "Herbert", "title"), ("x" * 201, "Herbert", "title"),
     ("Dune", "", "author"), ("Dune", "x" * 101, "author")],
)
def test_lengths(title, author, field):
    assert set(check_book(title, author, "reading")[1]) == {field}


def test_longest_allowed_lengths():
    assert check_book("x" * 200, "y" * 100, "reading")[1] == {}


@pytest.mark.parametrize("status", ["", "Done", "finished", "to read"])
def test_unknown_status(status):
    assert set(check_book("Dune", "Herbert", status)[1]) == {"status"}


@pytest.mark.parametrize("status", ["reading", "to-read"])
def test_only_finished_books_can_be_rated(status):
    assert check_book("Dune", "Herbert", status, "4")[1] == {"rating": "Only finished books can be rated."}


@pytest.mark.parametrize("rating", ["0", "6", "4.5", "five", "-1"])
def test_ratings_are_1_to_5(rating):
    assert set(check_book("Dune", "Herbert", "done", rating)[1]) == {"rating"}


def test_every_problem_at_once():
    assert set(check_book("", "", "nope", "9")[1]) == {"title", "author", "status", "rating"}


def test_same_book_ignores_capitals():
    assert same_book("Dune", "Frank Herbert", "DUNE", "frank herbert")
    assert not same_book("Dune", "Frank Herbert", "Dune Messiah", "Frank Herbert")
