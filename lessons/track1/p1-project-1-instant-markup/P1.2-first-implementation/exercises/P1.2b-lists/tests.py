"""Hidden tests for exercise P1.2b, "Lists".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A block of - lines is a list', stdin='Tea notes\n\nWe drink *green* tea & cake.\nEvery day.\n\nShopping list:\n\n- milk\n- honey\n\nLast words.\n')
def test_a_block_of_lines_is_a_list():
    import re
    page = " ".join(out.split())

    found = re.search(r"<ul[^>]*>(.*?)</ul>", page)
    assert found, "The two lines starting with - should become a <ul>"
    items = [i.strip() for i in re.findall(r"<li[^>]*>(.*?)</li>", found[1])]
    assert items == ["milk", "honey"], f"The list should have the items milk and honey, but it has {items}"


@case('The rest still works', stdin='Tea notes\n\nWe drink *green* tea & cake.\nEvery day.\n\nShopping list:\n\n- milk\n- honey\n\nLast words.\n')
def test_the_rest_still_works():
    import re
    page = " ".join(out.split())

    assert re.search(r"<h1[^>]*>\s*Tea notes\s*</h1>", page), "The first block should still be the <h1> title"
    assert re.search(r"<p[^>]*>\s*Last words\.\s*</p>", page), "Other blocks should still be <p> paragraphs"
    assert "<em>green</em>" in page and "&amp;" in page, "Emphasis and escaping should still work"


@case('Only some lines start with -', stdin='Title\n\nRemember:\n- the keys\n')
def test_only_some_lines_start_with():
    import re
    page = " ".join(out.split())

    assert "<ul" not in page, "Only one of the two lines starts with -, so that block is a paragraph"
    assert re.search(r"<p[^>]*>\s*Remember: - the keys\s*</p>", page), "A mixed block should be a <p>"


@case('An empty file')
def test_an_empty_file():
    import re
    page = " ".join(out.split())

    assert "<li" not in page and "<p" not in page, "An empty file has no list and no paragraphs"
