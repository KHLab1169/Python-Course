"""Hidden tests for exercise 5.7b, "Word lengths".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Each word maps to its length')
def test_each_word_maps_to_its_length():
    ds = [v for v in ns.values() if isinstance(v, dict) and len(v) >= 3 and all(isinstance(k, str) and v[k] == len(k) for k in v)]
    assert ds, 'Build a dictionary where each word maps to len(word)'


@case('Dictionary is printed')
def test_dictionary_is_printed():
    ds = [v for v in ns.values() if isinstance(v, dict) and len(v) >= 3]
    assert ds and str(ds[0]) in out, 'Print the dictionary'
