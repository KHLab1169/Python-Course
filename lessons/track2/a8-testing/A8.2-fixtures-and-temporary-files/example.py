# test_scores.py  -- run with: pytest -q test_scores.py
import csv

import pytest


def average_score(path):
    with open(path, newline="") as f:
        scores = [int(row["score"]) for row in csv.DictReader(f)]
    return sum(scores) / len(scores)


@pytest.fixture
def scores_csv(tmp_path):
    """A small CSV in a fresh temporary folder, unique to each test."""
    path = tmp_path / "scores.csv"
    path.write_text("name,score\nana,90\nben,70\n")
    return path


def test_average(scores_csv):
    assert average_score(scores_csv) == 80


def test_each_test_gets_a_fresh_folder(scores_csv):
    (scores_csv.parent / "extra.txt").write_text("only in this test")
    assert len(list(scores_csv.parent.iterdir())) == 2  # nothing left over from other tests