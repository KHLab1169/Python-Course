# Patch where it is used

motd.py picks a message of the day: it says from random import choice, and today_message() returns choice(MESSAGES). A test tries to make it predictable with monkeypatch.setattr(random, "choice", ...), and it still fails now and then.

Write motd.py and two tests: the broken one, marked xfail with a reason that explains why the patch misses, and a fixed one that patches the name where it is used. Then change motd so it needs no patching at all: today_message(pick=None) takes the chooser as a parameter, using choice when none is given, and test it with a plain function.

motd also has an old function, message_for_today(), kept for compatibility: it warns with a DeprecationWarning ("use today_message") and calls today_message. Test the warning with pytest.warns.

## Hints

- The fixed test patches motd.choice: monkeypatch.setattr(motd, "choice", lambda items: items[0]).
- The broken test fails only when random happens to pick another message, so make it fail every time: patch random.choice to return a message that isn't in MESSAGES. Then strict=True works.
- Default the parameter to None and use choice inside the function. A default of pick=choice would be bound once, when def runs, and the patch in the fixed test would no longer reach it.
- warnings.warn("message_for_today is deprecated; use today_message", DeprecationWarning, stacklevel=2) points the warning at the caller.

## Explanation

from random import choice copied a reference into motd when it was imported, so replacing random.choice later doesn't reach it. Patching motd.choice works, but passing the chooser in removes the need to patch at all, and the test reads as a normal function call. pytest.warns checks the deprecation is announced, so callers get told before the old name is removed.

## Checklist

- The broken test is a strict xfail whose reason explains why the patch misses
- The fixed test patches motd.choice
- today_message takes the chooser as a parameter, tested without monkeypatch
- pytest.warns checks message_for_today's DeprecationWarning and its message
