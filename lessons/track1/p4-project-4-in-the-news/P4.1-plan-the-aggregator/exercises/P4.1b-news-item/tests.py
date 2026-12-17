"""Hidden tests for exercise P4.1b, "News item".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Title, link and source')
def test_title_link_and_source():
    item = NewsItem("Snow tonight", "https://example.com/snow", "City")
    assert (item.title, item.link, item.source) == ("Snow tonight", "https://example.com/snow", "City"), "NewsItem(title, link, source) should keep all three"


@case('It prints readably')
def test_it_prints_readably():
    item = NewsItem("Snow tonight", "https://example.com/snow", "City")
    assert "Snow tonight" in str(item), f"print(item) shows {str(item)!r}: write __str__"
    assert "Snow tonight" in repr([item]), f"A list of items shows {[item]!r}: write __repr__"


@case('Items are separate')
def test_items_are_separate():
    first, second = NewsItem("A", "a", "X"), NewsItem("B", "b", "Y")
    assert (first.title, second.title) == ("A", "B"), "Each item should keep its own values: set them on self"
