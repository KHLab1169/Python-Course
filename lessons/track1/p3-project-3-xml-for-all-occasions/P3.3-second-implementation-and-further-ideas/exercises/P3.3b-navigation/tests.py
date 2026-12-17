"""Hidden tests for exercise P3.3b, "Navigation".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every page links to every page', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_every_page_links_to_every_page():
    import pathlib, re
    def page(path):
        file = pathlib.Path("public") / path
        assert file.is_file(), f"public/{path} is missing. The files are: " + ", ".join(sorted(p.as_posix() for p in pathlib.Path(".").rglob("*.html")))
        return " ".join(file.read_text(encoding="utf-8").split())

    for path, text in [("index.html", "Welcome"), ("pets/cats.html", "Cats purr"), ("pets/birds/owls.html", "Owls hoot."), ("about.html", "The end.")]:
        assert text in page(path), f"public/{path} doesn't have the page's own content"

    import os.path, html
    every = ["index.html", "pets/cats.html", "pets/birds/owls.html", "about.html"]
    for path in every:
        links = [html.unescape(a or b) for a, b in re.findall(r"""<a\b[^>]*?href=(?:"([^"]*)"|'([^']*)')""", page(path))]
        found = {os.path.normpath(os.path.join(os.path.dirname(path), link)) for link in links}
        missing = [target for target in every if target not in found and target != path]
        assert not missing, f"public/{path} has the links {links}. From its folder, none of them leads to {missing[0]}"


@case('The menu shows the titles', setup='with open("website.xml", "w", encoding="utf-8") as f:\n    f.write(\'<?xml version="1.0" encoding="utf-8"?>\\n<website title="Test site">\\n  <page name="index" title="Home"><h1>Welcome</h1><p>Hello <em>there</em>, you.</p></page>\\n  <directory name="pets">\\n    <page name="cats" title="Cats &amp; dogs"><p>Cats purr &amp; sleep.</p></page>\\n    <directory name="birds"><page name="owls" title="Owls"><p>Owls hoot.</p></page></directory>\\n  </directory>\\n  <page name="about" title="About"><p>The end.</p></page>\\n</website>\\n\')\n')
def test_the_menu_shows_the_titles():
    import pathlib, re
    def page(path):
        file = pathlib.Path("public") / path
        assert file.is_file(), f"public/{path} is missing. The files are: " + ", ".join(sorted(p.as_posix() for p in pathlib.Path(".").rglob("*.html")))
        return " ".join(file.read_text(encoding="utf-8").split())

    for path, text in [("index.html", "Welcome"), ("pets/cats.html", "Cats purr"), ("pets/birds/owls.html", "Owls hoot."), ("about.html", "The end.")]:
        assert text in page(path), f"public/{path} doesn't have the page's own content"

    import html
    for path in ("index.html", "pets/birds/owls.html"):
        text = html.unescape(re.sub(r"<title>.*?</title>", "", page(path)))
        for title in ("Cats & dogs", "About"):
            assert title in text, f"The menu in public/{path} doesn't show the title {title!r}"
