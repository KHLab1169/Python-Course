"""Hidden tests for exercise P3.1b, "Read it".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every page, at any depth', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_every_page_at_any_depth():
    for name, title in [("index", "Home"), ("cats", "Cats & dogs"), ("owls", "Owls"), ("about", "About")]:
        assert any(name in line and title in line for line in out.splitlines()), f"The page {name!r} with the title {title!r} isn't on a line of the output"


@case('A page without a title', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\nwith open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<website><page name="draft"><p>x</p></page><directory name="d"><page name="last" title="Last"/></directory></website>\')\n')
def test_a_page_without_a_title():
    assert "draft" in out and "Last" in out, "A page without a title shouldn't stop the program"
