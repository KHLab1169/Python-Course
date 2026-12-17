"""Hidden tests for exercise P2.2b, "Two series".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('An average of each run', setup='import sys\nfrom unittest.mock import MagicMock\nplt, fig, ax = MagicMock(), MagicMock(), MagicMock()\nplt.subplots.return_value, plt.figure.return_value, plt.gca.return_value, plt.gcf.return_value = (fig, ax), fig, ax, fig\nfig.add_subplot.return_value = fig.subplots.return_value = fig.gca.return_value = ax\nax.figure = ax.get_figure.return_value = fig\nlib = MagicMock(pyplot=plt)\nfor name, module in {"matplotlib": lib, "matplotlib.pyplot": plt, "matplotlib.dates": lib.dates, "matplotlib.ticker": lib.ticker}.items():\n    module.__fake__ = True\n    sys.modules[name] = module\nlib.drawn = (plt, fig, ax)\n')
def test_an_average_of_each_run():
    got = list(moving_average([1, 2, 3, 4], 2))
    assert got == [1.5, 2.5, 3.5], f"moving_average([1, 2, 3, 4], 2) gave {got}"


@case('Seven days', setup='import sys\nfrom unittest.mock import MagicMock\nplt, fig, ax = MagicMock(), MagicMock(), MagicMock()\nplt.subplots.return_value, plt.figure.return_value, plt.gca.return_value, plt.gcf.return_value = (fig, ax), fig, ax, fig\nfig.add_subplot.return_value = fig.subplots.return_value = fig.gca.return_value = ax\nax.figure = ax.get_figure.return_value = fig\nlib = MagicMock(pyplot=plt)\nfor name, module in {"matplotlib": lib, "matplotlib.pyplot": plt, "matplotlib.dates": lib.dates, "matplotlib.ticker": lib.ticker}.items():\n    module.__fake__ = True\n    sys.modules[name] = module\nlib.drawn = (plt, fig, ax)\n')
def test_seven_days():
    values = [14, 7, 21, 0, 7, 14, 7, 21, 0]
    got = list(moving_average(values, 7))
    assert len(got) == 3, f"9 values have 3 runs of 7, but the result has {len(got)} items"
    assert all(abs(a - b) < 1e-9 for a, b in zip(got, [10, 11, 10])), f"moving_average({values}, 7) gave {got}"


@case('The data stays as it was', setup='import sys\nfrom unittest.mock import MagicMock\nplt, fig, ax = MagicMock(), MagicMock(), MagicMock()\nplt.subplots.return_value, plt.figure.return_value, plt.gca.return_value, plt.gcf.return_value = (fig, ax), fig, ax, fig\nfig.add_subplot.return_value = fig.subplots.return_value = fig.gca.return_value = ax\nax.figure = ax.get_figure.return_value = fig\nlib = MagicMock(pyplot=plt)\nfor name, module in {"matplotlib": lib, "matplotlib.pyplot": plt, "matplotlib.dates": lib.dates, "matplotlib.ticker": lib.ticker}.items():\n    module.__fake__ = True\n    sys.modules[name] = module\nlib.drawn = (plt, fig, ax)\n')
def test_the_data_stays_as_it_was():
    values = [3, 1, 2]
    assert list(moving_average(values, 1)) == [3, 1, 2], "Runs of one value are the values themselves"
    assert values == [3, 1, 2], "moving_average changed the list it was given"
