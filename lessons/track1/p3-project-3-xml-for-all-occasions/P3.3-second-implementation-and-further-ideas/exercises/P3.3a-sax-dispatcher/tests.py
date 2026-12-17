"""Hidden tests for exercise P3.3a, "SAX dispatcher".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The same files as before', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_the_same_files_as_before():
    import pathlib, re
    def page(path):
        file = pathlib.Path("public") / path
        assert file.is_file(), f"public/{path} is missing. The files are: " + ", ".join(sorted(p.as_posix() for p in pathlib.Path(".").rglob("*.html")))
        return " ".join(file.read_text(encoding="utf-8").split())

    for path, text in [("index.html", "Welcome"), ("pets/cats.html", "Cats purr"), ("pets/birds/owls.html", "Owls hoot."), ("about.html", "The end.")]:
        assert text in page(path), f"public/{path} doesn't have the page's own content"

    home = page("index.html")
    assert "<h1>Welcome</h1>" in home and "<em>there</em>" in home and "you." in home, f"index.html should have everything inside the page element, but it is {home!r}"
    assert re.search(r"<title>\s*Home\s*</title>", home), "Put the page's title in <title>"


@case('Escaped text and attributes', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\nwith open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="links" title="Links"><p><a href="owls.html">Owls</a></p></page>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_escaped_text_and_attributes():
    import pathlib, re
    def page(path):
        file = pathlib.Path("public") / path
        assert file.is_file(), f"public/{path} is missing. The files are: " + ", ".join(sorted(p.as_posix() for p in pathlib.Path(".").rglob("*.html")))
        return " ".join(file.read_text(encoding="utf-8").split())

    for path, text in [("index.html", "Welcome"), ("pets/cats.html", "Cats purr"), ("pets/birds/owls.html", "Owls hoot."), ("about.html", "The end.")]:
        assert text in page(path), f"public/{path} doesn't have the page's own content"

    cats = page("pets/cats.html")
    assert "purr &amp; sleep" in cats, "The parser gives you & as plain text: escape it again in characters()"
    assert re.search("""<a href=["']owls.html["']>""", page("links.html")), "Tags inside a page should keep their attributes"


@case('A method for each tag', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_a_method_for_each_tag():
    import pathlib, re
    def page(path):
        file = pathlib.Path("public") / path
        assert file.is_file(), f"public/{path} is missing. The files are: " + ", ".join(sorted(p.as_posix() for p in pathlib.Path(".").rglob("*.html")))
        return " ".join(file.read_text(encoding="utf-8").split())

    for path, text in [("index.html", "Welcome"), ("pets/cats.html", "Cats purr"), ("pets/birds/owls.html", "Owls hoot."), ("about.html", "The end.")]:
        assert text in page(path), f"public/{path} doesn't have the page's own content"

    assert re.search(r"def start_page\b", code) and re.search(r"def end_page\b", code), "Write the methods start_page and end_page"
    assert re.search(r"getattr\(", code), "Find the method for a tag with getattr"
    assert "sax" in code, "Use xml.sax"
