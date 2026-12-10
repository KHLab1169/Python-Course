"""Hidden tests for exercise 11.3a, "Word frequency".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Most common word with its count', setup="open('text.txt', 'w').write('The cat sat. The cat ran!\\nA dog saw the cat, and the dog barked.\\n')")
def test_most_common_word_with_its_count():
    from collections import Counter
    words = [w.strip('.,!?;:"\'').lower() for w in open('text.txt').read().split()]
    counts = Counter(w for w in words if w)
    top, n = counts.most_common(1)[0]
    assert any(top in l.lower() and str(n) in l for l in out.splitlines()), f'The most common word is {top!r} ({n} times), ignoring capital letters and punctuation'


@case('Five words listed', setup="open('text.txt', 'w').write('The cat sat. The cat ran!\\nA dog saw the cat, and the dog barked.\\n')")
def test_five_words_listed():
    import re
    lines = [l for l in out.splitlines() if re.search(r'\d', l) and re.search(r'[A-Za-z]', l)]
    assert len(lines) >= 5, 'Print the five most common words with their counts'
