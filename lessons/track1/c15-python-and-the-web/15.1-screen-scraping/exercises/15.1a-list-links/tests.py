"""Hidden tests for exercise 15.1a, "List links".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds every link in your page')
def test_finds_every_link_in_your_page():

    from html.parser import HTMLParser
    classes = [v for v in ns.values() if isinstance(v, type) and issubclass(v, HTMLParser) and v is not HTMLParser]
    assert classes, "Write a class that inherits from HTMLParser, for example class LinkLister(HTMLParser):"
    assert out.strip(), "Print the links you found"


@case('Finds every href in another page, and skips <a> tags without one')
def test_finds_every_href_in_another_page_and_skips_a_tag():

    from html.parser import HTMLParser
    cls = [v for v in ns.values() if isinstance(v, type) and issubclass(v, HTMLParser) and v is not HTMLParser][0]
    PAGE = """<html><head><link href="style.css" rel="stylesheet"></head><body>
    <p>See <a href="https://example.org/one">one</a> and <A HREF="two.html">two</A>.</p>
    <a name="top">no link here</a> <div><a class="x" href="/three?id=3">three</a></div></body></html>"""
    try:
        p = cls()
    except TypeError:
        raise AssertionError("The tests make your parser with no arguments, like LinkLister(); give any extra __init__ arguments default values")
    _, printed = capture(p.feed, PAGE)
    found = []
    for v in vars(p).values():
        if isinstance(v, list):
            found += v
    text = printed + " " + " ".join(map(str, found))
    want = ["https://example.org/one", "two.html", "/three?id=3"]
    for w in want:
        assert w in text, f"Your parser missed the link {w!r} (attributes like HREF arrive in lower case as 'href')"
    assert None not in found, "An <a> tag with no href added None to your list: only keep links that have an href"
    assert "style.css" not in text, "Only collect href from <a> tags (a <link> tag is not a link on the page)"
