# --- motd.py ---
from random import choice

MESSAGES = ["Drink water.", "Stretch your legs.", "Commit early, commit often."]


def today_message():
    return choice(MESSAGES)


def message_for_today():
    return today_message()

# --- test_motd.py ---
import random

import pytest

import motd
