"""Hidden tests for exercise A6.Pb, "Docs".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('every function has runnable examples')
def test_every_function_has_runnable_examples():
    import doctest
    finder = doctest.DocTestFinder(recurse=False)
    missing = []
    total = 0
    for name in ['timed', 'retry', 'Timer', 'working_dir', 'chunked']:
        obj = ns.get(name)
        assert obj is not None, f'{name} is missing'
        tests = finder.find(obj, name, globs=dict(ns))
        n = sum(len(t.examples) for t in tests)
        total += n
        if n == 0:
            missing.append(name)
    assert not missing, 'Add doctest examples (>>> lines) to: ' + ', '.join(missing)


@case('all examples pass')
def test_all_examples_pass():
    import doctest, io
    finder = doctest.DocTestFinder(recurse=False)
    buf = io.StringIO()
    runner = doctest.DocTestRunner(verbose=False)
    for name in ['timed', 'retry', 'Timer', 'working_dir', 'chunked']:
        for t in finder.find(ns[name], name, globs=dict(ns)):
            runner.run(t, out=buf.write)
    assert runner.failures == 0, f'{runner.failures} doctest example(s) failed:\n' + buf.getvalue()[-800:]
