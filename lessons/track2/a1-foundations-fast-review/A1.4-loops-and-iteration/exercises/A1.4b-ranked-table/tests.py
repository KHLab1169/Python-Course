"""Hidden tests for exercise A1.4b, "Ranked table".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Ranked best first')
def test_ranked_best_first():
    t = ranked_table(['Ada', 'Grace', 'Linus', 'Guido', 'Margaret'], [91, 98, 78, 95, 88])
    assert isinstance(t, str), 'ranked_table should return the table as a string'
    order = [n for n in ['Grace', 'Guido', 'Ada', 'Margaret', 'Linus'] if n in t]
    pos = [t.index(n) for n in order]
    assert len(order) == 5 and pos == sorted(pos), 'Names should appear from the highest score to the lowest: Grace, Guido, Ada, Margaret, Linus'


@case('Rank numbers start at 1')
def test_rank_numbers_start_at_1():
    t = ranked_table(['Ada', 'Grace'], [91, 98])
    line = [l for l in t.splitlines() if 'Grace' in l][0]
    assert line.strip().startswith('1'), 'The top line should start with rank 1'


@case('Columns line up')
def test_columns_line_up():
    t = ranked_table(['Al', 'Margaret', 'Bo'], [5, 100, 42])
    rows = [l.rstrip() for l in t.splitlines() if any(n in l for n in ['Al', 'Margaret', 'Bo'])]
    ends = {len(r) for r in rows}
    assert len(ends) == 1, 'Right-align the score column so every row ends in the same column'
