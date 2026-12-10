"""Hidden tests for exercise 3.5b, "Secret code".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Encoding table')
def test_encoding_table():
    tabs = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(k, int) for k in v)]
    enc = [t for t in tabs if t.get(ord('a')) == ord('4') and t.get(ord('e')) == ord('3')]
    dec = [t for t in tabs if t.get(ord('4')) == ord('a') and t.get(ord('3')) == ord('e')]
    assert enc, 'Make a table with str.maketrans that turns a into 4, e into 3, i into 1 and o into 0'


@case('Decoding table')
def test_decoding_table():
    tabs = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(k, int) for k in v)]
    enc = [t for t in tabs if t.get(ord('a')) == ord('4') and t.get(ord('e')) == ord('3')]
    dec = [t for t in tabs if t.get(ord('4')) == ord('a') and t.get(ord('3')) == ord('e')]
    assert dec, 'Make a second table that turns the numbers back into vowels'


@case('Round trip')
def test_round_trip():
    tabs = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(k, int) for k in v)]
    enc = [t for t in tabs if t.get(ord('a')) == ord('4') and t.get(ord('e')) == ord('3')]
    dec = [t for t in tabs if t.get(ord('4')) == ord('a') and t.get(ord('3')) == ord('e')]
    strs = [v for v in ns.values() if isinstance(v, str) and any(c in v for c in 'aeio')]
    assert enc and any(s.translate(enc) in out and s in out for s in strs), 'Print the encoded message and the decoded message (which matches the original)'
