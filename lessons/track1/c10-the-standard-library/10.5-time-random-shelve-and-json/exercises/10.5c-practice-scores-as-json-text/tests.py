"""Hidden tests for exercise 10.5c, "Practice: Scores as JSON text".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Round trip')
def test_round_trip():
    t = scores_to_json({'ben': 3, 'ada': 5})
    assert scores_from_json(t) == {'ada': 5, 'ben': 3}


@case('Sorted and indented')
def test_sorted_and_indented():
    t = scores_to_json({'ben': 3, 'ada': 5})
    assert t.splitlines()[:2] == ['{', '  "ada": 5,'], 'Use indent=2 and sort_keys=True'


@case('Empty text')
def test_empty_text():
    assert scores_from_json('') == {} and scores_from_json('   ') == {}, 'Empty text gives an empty dictionary'


@case('Accents survive')
def test_accents_survive():
    t = scores_to_json({'Zoé': 1})
    assert 'Zoé' in t, 'Use ensure_ascii=False so accents stay readable'
    assert scores_from_json(t) == {'Zoé': 1}
