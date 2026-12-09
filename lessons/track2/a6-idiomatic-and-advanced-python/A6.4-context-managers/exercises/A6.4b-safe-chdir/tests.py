"""Hidden tests for exercise A6.4b, "Safe chdir".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('changes and restores')
def test_changes_and_restores():
    import os, tempfile
    start = os.getcwd(); target = tempfile.mkdtemp()
    with safe_chdir(target):
        assert os.path.samefile(os.getcwd(), target), 'Inside the block the current folder should be the target'
    assert os.getcwd() == start, 'After the block the original folder should be restored'


@case('restores after an exception')
def test_restores_after_an_exception():
    import os, tempfile
    start = os.getcwd(); target = tempfile.mkdtemp()
    try:
        with safe_chdir(target):
            raise RuntimeError('boom')
    except RuntimeError:
        pass
    assert os.getcwd() == start, 'The folder must be restored even when the block raises (use try/finally)'
