"""Hidden tests for exercise 11.1b, "Copy a file".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Both files copied', setup="open('poem.txt', 'w').write('Roses are red,\\nviolets are blue.\\n')\nopen('dot.png', 'wb').write(bytes([137, 80, 78, 71, 13, 10, 26, 10]) + bytes(40))")
def test_both_files_copied():
    import os, itertools
    files = [f for f in os.listdir('.') if os.path.isfile(f)]
    blobs = {f: open(f, 'rb').read() for f in files}
    pairs = [(a, b) for a, b in itertools.combinations(files, 2) if blobs[a] == blobs[b] and blobs[a]]
    assert len(pairs) >= 2, 'Make a copy of the text file and a copy of the image'
    assert any(any(x == 0 or x > 127 for x in blobs[a]) for a, b in pairs), 'Copy the image in binary mode so its bytes are copied exactly'
