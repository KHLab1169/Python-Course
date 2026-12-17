"""Hidden tests for exercise P2.2a, "Chart from file".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Reads the file', setup='import sys\nfrom unittest.mock import MagicMock\nplt, fig, ax = MagicMock(), MagicMock(), MagicMock()\nplt.subplots.return_value, plt.figure.return_value, plt.gca.return_value, plt.gcf.return_value = (fig, ax), fig, ax, fig\nfig.add_subplot.return_value = fig.subplots.return_value = fig.gca.return_value = ax\nax.figure = ax.get_figure.return_value = fig\nlib = MagicMock(pyplot=plt)\nfor name, module in {"matplotlib": lib, "matplotlib.pyplot": plt, "matplotlib.dates": lib.dates, "matplotlib.ticker": lib.ticker}.items():\n    module.__fake__ = True\n    sys.modules[name] = module\nlib.drawn = (plt, fig, ax)\n')
def test_reads_the_file():
    import pathlib
    pathlib.Path("mine.csv").write_text("# date,value\n2026-10-01,14.5\n\n2026-10-02,13\n# a comment in the middle\n2026-10-03,9.25\n")

    dates, values = read_series("mine.csv")
    assert list(values) == [14.5, 13.0, 9.25] and len(dates) == 3, f"read_series gave {dates!r} and {values!r}"


@case('Saves a PNG and a PDF', setup='import sys\nfrom unittest.mock import MagicMock\nplt, fig, ax = MagicMock(), MagicMock(), MagicMock()\nplt.subplots.return_value, plt.figure.return_value, plt.gca.return_value, plt.gcf.return_value = (fig, ax), fig, ax, fig\nfig.add_subplot.return_value = fig.subplots.return_value = fig.gca.return_value = ax\nax.figure = ax.get_figure.return_value = fig\nlib = MagicMock(pyplot=plt)\nfor name, module in {"matplotlib": lib, "matplotlib.pyplot": plt, "matplotlib.dates": lib.dates, "matplotlib.ticker": lib.ticker}.items():\n    module.__fake__ = True\n    sys.modules[name] = module\nlib.drawn = (plt, fig, ax)\n')
def test_saves_a_png_and_a_pdf():
    import pathlib
    pathlib.Path("mine.csv").write_text("# date,value\n2026-10-01,14.5\n\n2026-10-02,13\n# a comment in the middle\n2026-10-03,9.25\n")

    plot("mine.csv", "mine")
    import matplotlib
    saved = [str(call.args[0] if call.args else call.kwargs.get("fname")) for part in matplotlib.drawn for call in part.savefig.call_args_list]
    for name in ("mine.png", "mine.pdf"):
        assert any(s.endswith(name) for s in saved), f"plot('mine.csv', 'mine') should save {name}, but it saved {saved}"


@case('Title, labels and legend', setup='import sys\nfrom unittest.mock import MagicMock\nplt, fig, ax = MagicMock(), MagicMock(), MagicMock()\nplt.subplots.return_value, plt.figure.return_value, plt.gca.return_value, plt.gcf.return_value = (fig, ax), fig, ax, fig\nfig.add_subplot.return_value = fig.subplots.return_value = fig.gca.return_value = ax\nax.figure = ax.get_figure.return_value = fig\nlib = MagicMock(pyplot=plt)\nfor name, module in {"matplotlib": lib, "matplotlib.pyplot": plt, "matplotlib.dates": lib.dates, "matplotlib.ticker": lib.ticker}.items():\n    module.__fake__ = True\n    sys.modules[name] = module\nlib.drawn = (plt, fig, ax)\n')
def test_title_labels_and_legend():
    import pathlib
    pathlib.Path("mine.csv").write_text("# date,value\n2026-10-01,14.5\n\n2026-10-02,13\n# a comment in the middle\n2026-10-03,9.25\n")

    plot("mine.csv", "mine")
    import matplotlib
    plt, fig, ax = matplotlib.drawn
    def used(*calls):
        return any(call.called for call in calls)
    assert used(plt.plot, ax.plot, ax.plot_date), "Draw the values with plot()"
    assert used(plt.title, ax.set_title, fig.suptitle, plt.suptitle, ax.set), "Give the chart a title"
    assert used(ax.set) or used(plt.xlabel, ax.set_xlabel) and used(plt.ylabel, ax.set_ylabel), "Label both axes"
    assert used(plt.legend, ax.legend, fig.legend), "Add a legend"
