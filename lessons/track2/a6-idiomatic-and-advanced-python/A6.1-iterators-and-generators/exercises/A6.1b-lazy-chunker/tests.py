"""Hidden tests for exercise A6.1b, "Lazy chunker".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('chunks of n lines')
def test_chunks_of_n_lines():
    lines = [f'line {i}\n' for i in range(10)]
    open('data.txt', 'w', encoding='utf-8').writelines(lines)
    got = list(chunks('data.txt', 4))
    assert [len(c) for c in got] == [4, 4, 2], f'10 lines in chunks of 4 should give sizes 4, 4, 2, got {[len(c) for c in got]}'
    assert sum(got, []) == lines, 'All lines should come back in order'


@case('lazy: a generator')
def test_lazy_a_generator():
    import types
    open('d.txt', 'w').write('a\nb\n')
    assert isinstance(chunks('d.txt', 1), types.GeneratorType), 'chunks should be a generator so it never reads the whole file at once'
