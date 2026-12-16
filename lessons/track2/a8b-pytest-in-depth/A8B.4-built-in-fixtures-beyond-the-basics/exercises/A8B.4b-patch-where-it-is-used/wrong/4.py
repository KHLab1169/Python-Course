# --- motd.py ---
import warnings
from random import choice

MESSAGES = ["Drink water.", "Stretch your legs.", "Commit early, commit often."]


def today_message(pick=None):
    pick = pick or choice  # looked up on every call, so patching motd.choice still works
    return choice(MESSAGES)


def message_for_today():
    warnings.warn("message_for_today is deprecated; use today_message", DeprecationWarning, stacklevel=2)
    return today_message()

# --- test_motd.py ---
import random

import pytest

import motd


@pytest.mark.xfail(strict=True, reason="motd did `from random import choice`, so it has its own name "
                   "choice; replacing random.choice afterwards doesn't change it")
def test_patch_where_defined(monkeypatch):
    monkeypatch.setattr(random, "choice", lambda items: "not a real message")
    assert motd.today_message() == "not a real message"


def test_patch_where_used(monkeypatch):
    monkeypatch.setattr(motd, "choice", lambda items: items[0])
    assert motd.today_message() == "Drink water."


def test_chooser_passed_in():
    assert motd.today_message(pick=lambda items: items[-1]) == "Commit early, commit often."


def test_old_name_warns():
    with pytest.warns(DeprecationWarning, match="use today_message"):
        assert motd.message_for_today() in motd.MESSAGES
