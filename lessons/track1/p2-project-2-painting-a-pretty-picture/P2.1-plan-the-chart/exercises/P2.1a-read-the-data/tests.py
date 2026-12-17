"""Hidden tests for exercise P2.1a, "Read the data".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Dates and values')
def test_dates_and_values():
    import pathlib
    pathlib.Path("mine.csv").write_text("# date,value\n2026-10-01,14.5\n\n2026-10-02,13\n# a comment in the middle\n2026-10-03,9.25\n")

    dates, values = read_series("mine.csv")
    assert list(values) == [14.5, 13.0, 9.25], f"The values should be [14.5, 13.0, 9.25], but they were {values!r}"
    assert [str(d)[:10] for d in dates] == ["2026-10-01", "2026-10-02", "2026-10-03"], f"The dates were {dates!r}"


@case('The values are numbers')
def test_the_values_are_numbers():
    import pathlib
    pathlib.Path("mine.csv").write_text("# date,value\n2026-10-01,14.5\n\n2026-10-02,13\n# a comment in the middle\n2026-10-03,9.25\n")

    values = read_series("mine.csv")[1]
    assert all(isinstance(v, float) for v in values), f"Turn each value into a float: {values!r}"


@case('Only comments')
def test_only_comments():
    import pathlib
    pathlib.Path("none.csv").write_text("# nothing yet\n")
    dates, values = read_series("none.csv")
    assert list(dates) == [] and list(values) == [], "A file with only comments gives two empty lists"
