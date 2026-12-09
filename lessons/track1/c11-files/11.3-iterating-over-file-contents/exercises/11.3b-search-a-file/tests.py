"""Hidden tests for exercise 11.3b, "Search a file".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds matching lines, ignoring case', stdin='python\n', setup="open('notes.txt', 'w').write('Buy milk\\nLearn Python files\\nCall Grace\\nPython generators next\\n')")
def test_finds_matching_lines_ignoring_case():
    lines = open('notes.txt').read().splitlines()
    hits = [(i, l) for i, l in enumerate(lines, 1) if 'python' in l.lower()]
    assert hits, 'notes.txt should contain the word python'
    for i, l in hits:
        assert any(l.strip() in o and str(i) in o for o in out.splitlines()), f'Line {i} ({l.strip()!r}) should be printed with its number; match without caring about capitals'


@case('No false matches', stdin='milk\n', setup="open('notes.txt', 'w').write('Buy milk\\nLearn Python files\\nCall Grace\\nPython generators next\\n')")
def test_no_false_matches():
    lines = open('notes.txt').read().splitlines()
    for i, l in enumerate(lines, 1):
        if 'milk' not in l.lower():
            assert l.strip() not in out, 'Only print lines that contain the word'
