"""Hidden tests for exercise 11.2b, "Longest line".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds the longest line', setup="open('story.txt', 'w').write('Short\\nThis is the longest line here\\nMedium line\\n')")
def test_finds_the_longest_line():
    lines = open('story.txt').read().splitlines()
    longest = max(lines, key=len)
    assert longest in out, 'Print the longest line: ' + longest
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert float(len(longest)) in nums, 'Print its length too: ' + str(len(longest))
