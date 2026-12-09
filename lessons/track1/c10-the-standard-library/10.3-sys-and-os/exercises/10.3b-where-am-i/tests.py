"""Hidden tests for exercise 10.3b, "Where am I".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Current folder')
def test_current_folder():
    import os
    assert os.getcwd() in out, 'Print the current folder with os.getcwd()'


@case('Home folder')
def test_home_folder():
    import os
    assert os.path.expanduser('~') in out, "Print your home folder with os.path.expanduser('~')"


@case('Files in the folder', setup="open('grader_file_a.txt', 'w').write('x')")
def test_files_in_the_folder():
    assert 'grader_file_a.txt' in out, 'List the files in the current folder with os.listdir'
