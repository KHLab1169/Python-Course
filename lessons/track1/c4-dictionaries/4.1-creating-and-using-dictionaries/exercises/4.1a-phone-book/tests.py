"""Hidden tests for exercise 4.1a, "Phone book".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Missing name gives a message', stdin='Nobody Here\n')
def test_missing_name_gives_a_message():
    assert len(out.strip()) > 0, 'Print a polite message when the name is not in the phone book'


@case('Known name gives the number', stdin='Nobody Here\n')
def test_known_name_gives_the_number():
    books = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(k, str) for k in v)]
    assert books, 'Store the phone book in a dictionary'
    b = books[0]
    k = next(iter(b))
    assert str(b[k]) in rerun(k + '\n'), 'Typing a name from the dictionary should print that number'
