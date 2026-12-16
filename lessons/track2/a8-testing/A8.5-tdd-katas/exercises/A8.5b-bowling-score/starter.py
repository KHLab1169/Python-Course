# --- bowling.py ---
def score(rolls):
    pass

# --- test_bowling.py ---
from bowling import score


def test_gutter_game():
    assert score([0] * 20) == 0
