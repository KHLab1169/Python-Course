"""Hidden tests for exercise A1.2b, "Palindrome check".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Panama sentence')
def test_panama_sentence():
    assert is_palindrome('A man, a plan, a canal: Panama') is True, 'Ignore case and punctuation: the Panama sentence is a palindrome'


@case('Not a palindrome')
def test_not_a_palindrome():
    assert is_palindrome('Python') is False, 'Python is not a palindrome'


@case('Slice version agrees')
def test_slice_version_agrees():
    for t in ['No x in Nixon', 'racecar', 'Python', 'Step on no pets!']:
        assert is_palindrome_slice(t) == is_palindrome(t), f'Both versions should agree for {t!r}'
    assert is_palindrome_slice('Was it a car or a cat I saw?') is True, 'The slice version should also ignore case and punctuation'
