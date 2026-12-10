"""Hidden tests for exercise 14.3c, "Practice: A chat room's rules".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Joining')
def test_joining():
    room = ChatRoom()
    assert room.join("ann") == {"ann": ["Welcome, ann. Here: nobody else"]}
    assert room.join("bo") == {"ann": ["* bo joined"], "bo": ["Welcome, bo. Here: ann"]}
    assert room.join("al")["al"] == ["Welcome, al. Here: ann, bo"], "the others, alphabetically"


@case('Duplicate names')
def test_duplicate_names():
    room = ChatRoom()
    room.join("ann")
    try:
        room.join("ann")
    except ValueError:
        pass
    else:
        raise AssertionError('a name already in the room raises ValueError')


@case('Messages go to everyone else')
def test_messages_go_to_everyone_else():
    room = ChatRoom()
    for n in ("ann", "bo", "cy"):
        room.join(n)
    assert room.say("bo", "hi all") == {"ann": ["bo: hi all"], "cy": ["bo: hi all"]}
    solo = ChatRoom()
    solo.join("zed")
    assert solo.say("zed", "anyone?") == {}, "nobody else to tell"


@case('/who and unknown senders')
def test_who_and_unknown_senders():
    room = ChatRoom()
    for n in ("cy", "ann"):
        room.join(n)
    assert room.say("cy", "/who") == {"cy": ["Here: ann, cy"]}
    try:
        room.say("ghost", "boo")
    except KeyError:
        pass
    else:
        raise AssertionError('an unknown sender raises KeyError')


@case('Leaving')
def test_leaving():
    room = ChatRoom()
    for n in ("ann", "bo"):
        room.join(n)
    assert room.leave("ann") == {"bo": ["* ann left"]}
    assert room.say("bo", "/who") == {"bo": ["Here: bo"]}
    assert room.join("ann")["ann"] == ["Welcome, ann. Here: bo"], "the name is free again"
