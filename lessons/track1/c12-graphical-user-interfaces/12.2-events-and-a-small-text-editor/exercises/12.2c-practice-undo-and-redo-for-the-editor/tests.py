"""Hidden tests for exercise 12.2c, "Practice: Undo and redo for the editor".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Typing and deleting')
def test_typing_and_deleting():
    b = Buffer()
    assert b.text == ""
    b.type("hello")
    b.type(" world")
    assert b.text == "hello world"
    b.delete(6)
    assert b.text == "hello"
    b.delete(0)
    assert b.text == "hello", "deleting 0 characters changes nothing"
    b.delete(99)
    assert b.text == "", "deleting more than there is empties the text"


@case('Undo steps back one change at a time')
def test_undo_steps_back_one_change_at_a_time():
    b = Buffer()
    b.type("a")
    b.type("b")
    b.delete(1)
    assert b.undo() is True and b.text == "ab"
    assert b.undo() is True and b.text == "a"
    assert b.undo() is True and b.text == ""
    assert b.undo() is False and b.text == "", "nothing left to undo"


@case('Redo repeats what was undone')
def test_redo_repeats_what_was_undone():
    b = Buffer()
    b.type("hello")
    b.type(" world")
    b.undo()
    assert b.redo() is True and b.text == "hello world"
    assert b.redo() is False, "nothing left to redo"


@case('A new change clears the redo history')
def test_a_new_change_clears_the_redo_history():
    b = Buffer()
    b.type("one")
    b.type("two")
    b.undo()
    b.type("three")
    assert b.text == "onethree"
    assert b.redo() is False, "after a new change, the undone 'two' is gone"
    assert b.undo() is True and b.text == "one"
