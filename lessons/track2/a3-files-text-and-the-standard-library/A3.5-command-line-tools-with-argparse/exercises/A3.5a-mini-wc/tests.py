"""Hidden tests for exercise A3.5a, "Mini wc".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('All counts by default', setup="open('a.txt', 'w').write('one two\\nthree\\n')\nopen('b.txt', 'w').write('four five six\\n')")
def test_all_counts_by_default():
    main(['a.txt'])
    _, p = capture(main, ['a.txt'])
    nums = p.split()
    assert '2' in nums and '3' in nums and '14' in nums, 'a.txt has 2 lines, 3 words, 14 characters'


@case('-l shows only lines', setup="open('a.txt', 'w').write('one two\\nthree\\n')\nopen('b.txt', 'w').write('four five six\\n')")
def test_l_shows_only_lines():
    _, p = capture(main, ['-l', 'a.txt'])
    nums = p.split()
    assert '2' in nums and '14' not in nums and '3' not in nums, 'With -l, print only the line count'


@case('Several files get a total', setup="open('a.txt', 'w').write('one two\\nthree\\n')\nopen('b.txt', 'w').write('four five six\\n')")
def test_several_files_get_a_total():
    _, p = capture(main, ['-w', 'a.txt', 'b.txt'])
    assert 'total' in p.lower() and '6' in p.split(), 'With two files print a total line: 3 + 3 = 6 words'
