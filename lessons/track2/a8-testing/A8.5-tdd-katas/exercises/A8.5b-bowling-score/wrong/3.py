# --- bowling.py ---
def score(rolls: list[int]) -> int:
    """Total score of a complete ten-pin game, given every roll in order."""
    total = 0
    i = 0
    while i < len(rolls) - 2:
        if rolls[i] == 10:  # strike: 10 plus the next two rolls
            total += 10 + rolls[i + 1] + rolls[i + 2]
            i += 1
        elif rolls[i] + rolls[i + 1] == 10:  # spare: 10 plus the next roll
            total += 10 + rolls[i + 2]
            i += 2
        else:  # open frame
            total += rolls[i] + rolls[i + 1]
            i += 2
    return total


# --- test_bowling.py ---
# TDD order, one commit per green test:
# gutter game -> all ones -> one spare -> one strike -> perfect game -> all spares -> tenth frame
from bowling import score


def roll_many(n, pins):
    return [pins] * n


def test_gutter_game():
    assert score(roll_many(20, 0)) == 0


def test_all_ones():
    assert score(roll_many(20, 1)) == 20


def test_one_spare():
    assert score([5, 5, 3] + roll_many(17, 0)) == 16


def test_one_strike():
    assert score([10, 3, 4] + roll_many(16, 0)) == 24


def test_perfect_game():
    assert score(roll_many(12, 10)) == 300


def test_all_spares():
    assert score(roll_many(21, 5)) == 150


def test_spare_in_tenth_frame_gets_one_bonus_roll():
    assert score(roll_many(18, 0) + [7, 3, 10]) == 20


def test_realistic_game():
    rolls = [10, 7, 3, 9, 0, 10, 0, 8, 8, 2, 0, 6, 10, 10, 10, 8, 1]
    assert score(rolls) == 167