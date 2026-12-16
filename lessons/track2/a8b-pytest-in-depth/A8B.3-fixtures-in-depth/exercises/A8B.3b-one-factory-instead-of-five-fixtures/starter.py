# --- chat.py ---
from dataclasses import dataclass


@dataclass
class User:
    pass


def can_invite(inviter, invitee):
    pass

# --- conftest.py ---
import pytest

from chat import User

# --- test_invites.py ---
from chat import can_invite
