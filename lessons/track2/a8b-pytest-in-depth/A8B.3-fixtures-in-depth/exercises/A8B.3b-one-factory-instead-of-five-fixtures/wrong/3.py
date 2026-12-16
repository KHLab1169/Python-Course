# --- chat.py ---
from dataclasses import dataclass


@dataclass
class User:
    name: str
    email: str | None
    admin: bool = False
    team: str | None = None


def can_invite(inviter, invitee):
    if invitee.email is None:
        return False
    if inviter.admin or invitee.admin:
        return True
    return inviter.team is not None and inviter.team == invitee.team

# --- conftest.py ---
import itertools

import pytest

from chat import User

_missing = object()


@pytest.fixture
def make_user():
    counter = itertools.count(1)

    def make(name=None, email=_missing, admin=False, team="red"):
        n = next(counter)
        name = name or f"user{n}"
        if email is _missing:
            email = f"{name}@example.com"
        return User(name, email, admin, team)

    return make

# --- test_invites.py ---
from chat import can_invite


def test_admin_invites_anyone(make_user):
    assert can_invite(make_user(admin=True, team=None), make_user(team="blue"))


def test_member_invites_own_team(make_user):
    assert can_invite(make_user(team="red"), make_user(team="red"))


def test_member_cannot_invite_other_team(make_user):
    assert not can_invite(make_user(team="red"), make_user(team="blue"))


def test_nobody_invites_a_user_without_email(make_user):
    assert not can_invite(make_user(admin=True), make_user(email=None))


def test_user_without_team_cannot_invite(make_user):
    assert not can_invite(make_user(team=None), make_user(team=None))


def test_default_emails_are_unique(make_user):
    assert make_user().email != make_user().email

