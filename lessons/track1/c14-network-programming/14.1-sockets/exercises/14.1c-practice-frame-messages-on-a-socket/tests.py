"""Hidden tests for exercise 14.1c, "Practice: Frame messages on a socket".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Encoding')
def test_encoding():
    assert encode("hi") == b"\x00\x00\x00\x02hi"
    assert encode("") == b"\x00\x00\x00\x00"
    assert encode("é") == b"\x00\x00\x00\x02\xc3\xa9", "the length counts bytes: é is 2 bytes in UTF-8"


@case('Several messages in one read')
def test_several_messages_in_one_read():
    assert decode(encode("hi") + encode("yo")) == (["hi", "yo"], b"")
    assert decode(encode("") + encode("x")) == (["", "x"], b"")


@case('Partial messages wait for the rest')
def test_partial_messages_wait_for_the_rest():
    data = encode("hello") + encode("world")
    first, rest = decode(data[:12])
    assert first == ["hello"], "the first message is complete"
    assert rest == data[9:12], "the start of the second is kept"
    more, rest = decode(rest + data[12:])
    assert (more, rest) == (["world"], b"")
    assert decode(b"\x00\x00") == ([], b"\x00\x00"), "even the length can arrive in pieces"


@case('Byte by byte')
def test_byte_by_byte():
    data = encode("one") + encode("två") + encode("three")
    got, buf = [], b""
    for i in range(len(data)):
        buf += data[i : i + 1]
        msgs, buf = decode(buf)
        got += msgs
    assert got == ["one", "två", "three"] and buf == b""
