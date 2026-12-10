"""Hidden tests for exercise 17.2c, "Practice: Pack data the way C lays it out".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Packing')
def test_packing():
    assert pack_reading(7, -40, "C") == b"\x07\x00\xd8\xff\xff\xffC\x00\x00\x00"
    assert len(pack_reading(65535, 2**31 - 1, "kPa")) == 10


@case('Round trip')
def test_round_trip():
    data = pack_reading(1, 21, "C") + pack_reading(2, -5, "hPa") + pack_reading(300, 0, "")
    assert unpack_readings(data) == [(1, 21, "C"), (2, -5, "hPa"), (300, 0, "")]
    assert unpack_readings(b"") == []


@case('Units of four characters')
def test_units_of_four_characters():
    assert unpack_readings(pack_reading(9, 1, "mbar")) == [(9, 1, "mbar")]
    try:
        pack_reading(9, 1, "volts")
    except ValueError:
        pass
    else:
        raise AssertionError('a unit longer than 4 characters raises ValueError')


@case('Wrong lengths')
def test_wrong_lengths():
    try:
        unpack_readings(b"\x00" * 15)
    except ValueError:
        pass
    else:
        raise AssertionError('15 bytes is not a whole number of 10-byte records')
    try:
        unpack_readings(b"\x00" * 9)
    except ValueError:
        pass
    else:
        raise AssertionError('9 bytes is too short')
