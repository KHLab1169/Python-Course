# One factory instead of five fixtures

A team-chat app has User(name, email, admin=False, team=None) and a function can_invite(inviter, invitee): admins can invite anyone; other users can invite people in their own team; nobody can invite a user without an email. A suite has grown five fixtures: admin, member, member_of_other_team, user_without_email and second_member.

Write the code and replace the five fixtures with one factory fixture, make_user, in conftest.py, with sensible defaults so a test passes only what matters to it. Make the factory give every user a unique email unless told otherwise, and write at least five tests of can_invite with it.

Put User and can_invite in chat.py.

## Hints

- The fixture returns an inner function: def make(name=None, **changes). A counter inside the fixture gives each user a different default name and email.
- email=None must still be possible: use a sentinel default (missing = object()) to tell "not given" from "given as None".
- A test that needs two users in one team calls make_user(team="red") twice; the test now shows what matters.

## Explanation

Each test now says exactly what is special about its users, such as make_user(admin=True) or make_user(email=None), instead of hiding it in a fixture name you must look up. Unique default emails prevent a quiet clash when a test makes several users. The sentinel default is a standard trick for "None is a real value here".

## Checklist

- One make_user factory fixture in conftest.py replaces the five fixtures
- Defaults give every user a unique name and email
- email=None is still possible
- At least five tests of can_invite, each passing only the fields that matter
