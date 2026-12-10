"""Hidden tests for exercise 15.1c, "Practice: Collect the links on a page".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Basic links')
def test_basic_links():
    assert links('<a href="/a">A</a> <a href="#top">top</a> <a href=" /b ">B</a> <a href="/a">again</a>') == ["/a", "/b"]


@case('Tags and attributes written differently')
def test_tags_and_attributes_written_differently():
    html = '<A HREF="/x">x</A><a class="nav" href=/y>y</a><a title="no link">z</a><a href="">e</a><link href="/style.css">'
    assert links(html) == ["/x", "/y"], "tag names in any case, unquoted values; <link> is not a link"


@case('Entities are decoded')
def test_entities_are_decoded():
    assert links('<a href="/search?a=1&amp;b=2">s</a>') == ["/search?a=1&b=2"]


@case('No links')
def test_no_links():
    assert links("<p>Nothing <b>here</b></p>") == []
    assert links("") == []


@case('Uses HTMLParser')
def test_uses_htmlparser():
    assert "HTMLParser" in code, "subclass html.parser.HTMLParser"
    assert "re.findall" not in code and "re.search" not in code, "parse the HTML instead of matching it with regular expressions"
