"""Hidden tests for exercise 19.1b, "Improve in steps".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Items are numbered, and done removes one', stdin='add\nBuy tea\nadd\nCall Grace\nlist\ndone\n1\nlist\nquit\n')
def test_items_are_numbered_and_done_removes_one():

    import re
    assert re.search(r"1\W+Buy tea", out), "Number the items when listing, such as  1. Buy tea"
    last = out.rsplit("Buy tea", 1)[-1]
    assert "Call Grace" in last, "After done, list should still show Call Grace"
    assert re.search(r"1\W+Call Grace", out), "After Buy tea is done, Call Grace becomes item 1"


@case('The list is still there next time', stdin='add\nWater plants\nquit\n')
def test_the_list_is_still_there_next_time():

    again = rerun(stdin="list\nquit\n")
    assert "Water plants" in again, "Save the list to a file after each change and load it when the program starts, so a second run still lists Water plants"


@case('Commands are understood with capitals and spaces', stdin=' Add \nFeed cat\nLIST\nquit\n')
def test_commands_are_understood_with_capitals_and_spaces():

    assert "Feed cat" in out, "Accept  Add  and  LIST  too: tidy the command with .strip().lower()"


@case('A bad item number gets a message', stdin='add\nOne thing\ndone\n7\ndone\nabc\nlist\nquit\n')
def test_a_bad_item_number_gets_a_message():

    assert "One thing" in out.rsplit("abc", 1)[-1] or out.count("One thing") >= 2, "done with a number that does not exist should not remove anything"
