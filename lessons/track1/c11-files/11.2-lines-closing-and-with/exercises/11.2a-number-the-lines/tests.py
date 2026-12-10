"""Hidden tests for exercise 11.2a, "Number the lines".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Each line is numbered', setup="open('story.txt', 'w').write('Once upon a time\\nthere was a snake\\nthat learned to code.\\n')")
def test_each_line_is_numbered():
    import os
    orig = open('story.txt').read().splitlines()
    ok = False
    for f in os.listdir('.'):
        if f == 'story.txt' or not os.path.isfile(f):
            continue
        try:
            lines = open(f).read().splitlines()
        except Exception:
            continue
        if len(lines) == len(orig) and all(o in l and str(i) in l.replace(o, '') for i, (o, l) in enumerate(zip(orig, lines), 1)):
            ok = True
    assert ok, 'Write a new file with the same lines as story.txt, each starting with its number (1, 2, 3...)'
