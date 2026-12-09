"""Hidden tests for exercise A2.2a, "Multi-key sort".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Department then salary')
def test_department_then_salary():
    staff = [{'name': 'Ada', 'dept': 'Eng', 'salary': 120000}, {'name': 'Bo', 'dept': 'Sales', 'salary': 70000}, {'name': 'Cy', 'dept': 'Eng', 'salary': 135000}, {'name': 'Di', 'dept': 'Ops', 'salary': 80000}, {'name': 'Ed', 'dept': 'Sales', 'salary': 95000}]
    assert [e['name'] for e in rank(staff)] == ['Cy', 'Ada', 'Di', 'Ed', 'Bo'], 'Expected Cy, Ada, Di, Ed, Bo: departments A to Z, highest salary first within each'


@case('Does not change the input')
def test_does_not_change_the_input():
    staff = [{'name': 'A', 'dept': 'Z', 'salary': 1}, {'name': 'B', 'dept': 'A', 'salary': 2}]
    rank(staff)
    assert staff[0]['name'] == 'A', 'Return a new sorted list instead of sorting the input in place'
