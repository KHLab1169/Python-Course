"""Hidden tests for exercise A3.2b, "Group totals".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Totals per region', setup="open('sales.csv', 'w').write('date,region,amount\\n2026-10-01,Quebec,120.50\\n2026-10-01,Ontario,80\\n2026-10-02,Quebec,40\\n2026-10-02,BC,300\\n2026-10-03,Ontario,95.25\\n')")
def test_totals_per_region():
    t = totals_by_region('sales.csv')
    assert abs(t['Quebec'] - 160.5) < 1e-9 and abs(t['Ontario'] - 175.25) < 1e-9 and t['BC'] == 300, 'Expected Quebec 160.5, Ontario 175.25, BC 300'


@case('Largest first', setup="open('sales.csv', 'w').write('date,region,amount\\n2026-10-01,Quebec,120.50\\n2026-10-01,Ontario,80\\n2026-10-02,Quebec,40\\n2026-10-02,BC,300\\n2026-10-03,Ontario,95.25\\n')")
def test_largest_first():
    t = totals_by_region('sales.csv')
    keys = [k for k, _ in t] if isinstance(t, list) else list(t)
    assert keys == ['BC', 'Ontario', 'Quebec'], 'Order should be BC, Ontario, Quebec (largest total first)'
