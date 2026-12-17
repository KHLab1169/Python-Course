"""Hidden tests for exercise P3.2a, "Generate pages".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('One file for each page', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_one_file_for_each_page():
    import pathlib, re
    def page(path):
        file = pathlib.Path("public") / path
        assert file.is_file(), f"public/{path} is missing. The files are: " + ", ".join(sorted(p.as_posix() for p in pathlib.Path(".").rglob("*.html")))
        return " ".join(file.read_text(encoding="utf-8").split())

    for name, text in [("index", "Welcome"), ("cats", "Cats purr"), ("owls", "Owls hoot."), ("about", "The end.")]:
        assert text in page(name + ".html"), f"public/{name}.html doesn't have the page's own content"


@case('The content is whole', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_the_content_is_whole():
    import pathlib, re
    def page(path):
        file = pathlib.Path("public") / path
        assert file.is_file(), f"public/{path} is missing. The files are: " + ", ".join(sorted(p.as_posix() for p in pathlib.Path(".").rglob("*.html")))
        return " ".join(file.read_text(encoding="utf-8").split())

    home = page("index.html")
    assert "<h1>Welcome</h1>" in home and "<em>there</em>" in home and "you." in home, f"index.html should have everything inside the page element, but it is {home!r}"
    assert "purr &amp; sleep" in page("cats.html"), "The & in the text should still be &amp; in the HTML"


@case('Header and footer', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_header_and_footer():
    import pathlib, re
    def page(path):
        file = pathlib.Path("public") / path
        assert file.is_file(), f"public/{path} is missing. The files are: " + ", ".join(sorted(p.as_posix() for p in pathlib.Path(".").rglob("*.html")))
        return " ".join(file.read_text(encoding="utf-8").split())

    home = page("index.html").lower()
    assert home.startswith("<!doctype html") and home.endswith("</html>"), "Each file should start with <!DOCTYPE html> and end with </html>"
    assert re.search(r"<title>\s*home\s*</title>", home), "Put the page's title in <title>"
