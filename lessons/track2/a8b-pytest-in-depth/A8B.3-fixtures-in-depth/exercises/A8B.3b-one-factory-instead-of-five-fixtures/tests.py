"""Hidden tests for exercise A8B.3b, "One factory instead of five fixtures".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Admins', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_admins():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    User, can_invite = find("User", "chat"), find("can_invite", "chat")
    admin = User("ann", "ann@example.com", admin=True, team="red")
    assert can_invite(admin, User("bob", "bob@example.com", team="blue")), "an admin can invite someone in another team, but can_invite said no"
    assert can_invite(admin, User("cy", "cy@example.com")), "an admin can invite someone without a team, but can_invite said no"


@case('Members', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_members():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    User, can_invite = find("User", "chat"), find("can_invite", "chat")
    member = User("ann", "ann@example.com", team="red")
    assert can_invite(member, User("bob", "bob@example.com", team="red")), "a member can invite someone in their own team, but can_invite said no"
    assert not can_invite(member, User("cy", "cy@example.com", team="blue")), "a member can't invite someone in another team, but can_invite said yes"
    assert not can_invite(member, User("di", "di@example.com", admin=True, team="blue")), "it's the inviter who must be an admin, not the person invited"


@case('Nobody without an email', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_nobody_without_an_email():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    User, can_invite = find("User", "chat"), find("can_invite", "chat")
    nobody = User("bob", None, team="red")
    assert not can_invite(User("ann", "ann@example.com", team="red"), nobody), "a member can't invite a user without an email, but can_invite said yes"
    assert not can_invite(User("ann", "ann@example.com", admin=True), nobody), "an admin can't invite a user without an email either, but can_invite said yes"
