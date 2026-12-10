"""Hidden tests for exercise 10.1c, "Practice: Your own module".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('main.py prints the results')
def test_main_py_prints_the_results():
    lines = out.strip().split('\n')
    assert lines == ['5', 'quick'], f'main.py should print 5 and quick on two lines, got {lines}'


@case("The module's functions")
def test_the_module_s_functions():
    import importlib, sys
    sys.modules.pop('textstats', None)
    import textstats
    assert textstats.word_count('  a  b c ') == 3
    assert textstats.longest_word('hi hello hey') == 'hello' and textstats.longest_word('') == ''


@case('Importing prints nothing')
def test_importing_prints_nothing():
    import importlib, sys, io, contextlib
    sys.modules.pop('textstats', None)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import textstats
    assert buf.getvalue() == '', 'Put the module\'s own test code under if __name__ == "__main__":'
