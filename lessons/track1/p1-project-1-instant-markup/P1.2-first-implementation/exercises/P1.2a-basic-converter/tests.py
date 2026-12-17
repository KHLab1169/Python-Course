"""Hidden tests for exercise P1.2a, "Basic converter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The title and the paragraphs', stdin='Tea notes\n\nWe drink *green* tea & cake.\nEvery day.\n\nShopping list:\n\n- milk\n- honey\n\nLast words.\n')
def test_the_title_and_the_paragraphs():
    import re
    page = " ".join(out.split())

    assert re.search(r"<h1[^>]*>\s*Tea notes\s*</h1>", page), "The first block should be the <h1> title"
    assert len(re.findall(r"<h1\b", page)) == 1, "Only the first block is an <h1>"
    assert re.search(r"<p[^>]*>\s*Last words\.\s*</p>", page), "The other blocks should be <p> paragraphs"


@case('Emphasis and escaping', stdin='Tea notes\n\nWe drink *green* tea & cake.\nEvery day.\n\nShopping list:\n\n- milk\n- honey\n\nLast words.\n')
def test_emphasis_and_escaping():
    import re
    page = " ".join(out.split())

    assert "<em>green</em>" in page, "*green* should become <em>green</em>"
    assert "tea &amp; cake" in page, "The & in the text should be written as &amp;: use html.escape"


@case('Text that looks like a tag', stdin='Title\n\nSome <script> that is *loud*.\n')
def test_text_that_looks_like_a_tag():
    import re
    page = " ".join(out.split())

    assert "<script>" not in page and "&lt;script&gt;" in page, "A < in the text must not make a tag: escape the block before you add your own tags"
    assert "<em>loud</em>" in page, "Escape first and add <em> after, or your own tags get escaped too"
