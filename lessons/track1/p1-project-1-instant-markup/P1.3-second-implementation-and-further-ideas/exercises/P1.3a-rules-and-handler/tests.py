"""Hidden tests for exercise P1.3a, "Rules and handler".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The same page as before', stdin='Tea notes\n\nWe drink *green* tea & cake.\nEvery day.\n\nShopping list:\n\n- milk\n- honey\n\nLast words.\n')
def test_the_same_page_as_before():
    import re
    page = " ".join(out.split())

    assert re.search(r"<h1[^>]*>\s*Tea notes\s*</h1>", page), "The first block should be the <h1> title"
    assert "<em>green</em>" in page and "&amp;" in page, "Emphasis and escaping should still work"
    assert re.search(r"<p[^>]*>\s*Last words\.\s*</p>", page), "Other blocks should be <p> paragraphs"
    items = [i.strip() for i in re.findall(r"<li[^>]*>(.*?)</li>", page)]
    assert items == ["milk", "honey"], f"The list items should be milk and honey, but they were {items}"
    assert page.count("<ul") == page.count("</ul>") == 1, "The two list lines make one <ul>"


@case('A list at the end is closed', stdin='Title\n\n- one\n- two\n')
def test_a_list_at_the_end_is_closed():
    import re
    page = " ".join(out.split())

    assert page.count("<ul") == page.count("</ul>") == 1, "A list that ends the file still needs its </ul>"


@case('Defines Handler and Rule', stdin='Tea notes\n\nWe drink *green* tea & cake.\nEvery day.\n\nShopping list:\n\n- milk\n- honey\n\nLast words.\n')
def test_defines_handler_and_rule():
    import re
    page = " ".join(out.split())

    missing = [n for n in ("Handler", "Rule") if not isinstance(ns.get(n), type)]
    assert not missing, "Define the class " + " and ".join(missing) + " (the task names both)"
