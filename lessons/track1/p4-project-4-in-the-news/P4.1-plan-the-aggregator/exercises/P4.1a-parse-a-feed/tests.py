"""Hidden tests for exercise P4.1a, "Parse a feed".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Titles and links of a saved feed')
def test_titles_and_links_of_a_saved_feed():
    import pathlib, re
    pathlib.Path("feed.xml").write_text("""<rss version="2.0"><channel><title>T</title><item><title>Snow tonight</title><link>https://example.com/snow</link></item><item><title>Bike lanes</title><link>https://example.com/bikes</link></item></channel></rss>""")
    assert len(re.findall(r"https?://", out)) >= 2, "Print the title and the link of every item"
    import xml.etree.ElementTree as ET
    for file in pathlib.Path(".").glob("*.xml"):
        if file.name != "feed.xml":
            for item in ET.parse(file).iter("item"):
                assert item.findtext("title") in out and (item.findtext("link") or "") in out, f"The item {item.findtext('title')!r} isn't in the output"
