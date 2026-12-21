"""Hidden tests for exercise A8C.5b, "The same check as a state machine".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A RuleBasedStateMachine subclass', static=True)
def test_a_rulebasedstatemachine_subclass():
    assert "RuleBasedStateMachine)" in code.replace(" ", ""), "define a class that inherits from RuleBasedStateMachine"


@case('Rules for put, get and delete', static=True)
def test_rules_for_put__get_and_delete():
    import re

    assert len(re.findall(r"@rule\(", code)) >= 3, "write a @rule(...) method for each of put, get and delete"


@case('An invariant and a TestCase', static=True)
def test_an_invariant_and_a_testcase():
    assert "@invariant()" in code, "add an @invariant() method that compares the store with the model after every step"
    assert ".TestCase" in code, "end with TestStore = YourMachine.TestCase, so pytest runs it"
