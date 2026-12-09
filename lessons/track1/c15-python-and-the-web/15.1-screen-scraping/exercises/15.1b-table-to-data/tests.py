"""Hidden tests for exercise 15.1b, "Table to data".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Each row becomes a dictionary keyed by the headers')
def test_each_row_becomes_a_dictionary_keyed_by_the_heade():

    from html.parser import HTMLParser
    class _Ref(HTMLParser):
        def __init__(self):
            super().__init__(); self.rows = []; self.cell = None
        def handle_starttag(self, tag, attrs):
            if tag == "tr": self.rows.append([])
            elif tag in ("td", "th") and self.rows: self.rows[-1].append(""); self.cell = True
        def handle_endtag(self, tag):
            if tag in ("td", "th"): self.cell = None
        def handle_data(self, data):
            if self.cell and self.rows: self.rows[-1][-1] += data.strip()
    tables = [v for v in ns.values() if isinstance(v, str) and "<table" in v.lower()]
    assert tables, "Keep the HTML table in a string, such as TABLE = \"\"\"<table>...</table>\"\"\""
    ref = _Ref(); ref.feed(tables[0])
    expect = [dict(zip(ref.rows[0], r)) for r in ref.rows[1:]]
    def same(got):
        if not (isinstance(got, list) and len(got) == len(expect) and all(isinstance(d, dict) for d in got)):
            return False
        for g, e in zip(got, expect):
            if set(g) != set(e):
                return False
            for k in e:
                if str(g[k]).strip() != e[k] and not (isinstance(g[k], (int, float)) and abs(float(g[k]) - float(e[k])) < 1e-9):
                    return False
        return True
    lists = [v for v in ns.values() if isinstance(v, list) and v and all(isinstance(d, dict) for d in v)]
    assert lists, "Build a list of dictionaries, one per data row, for example with dict(zip(headers, row))"
    assert any(same(v) for v in lists), f"Your list of dictionaries should be {expect}, but it is {lists[0]}"
    assert out.strip(), "Print the dictionaries"
