import contextlib, io, re
import pytest
from pathlib import Path

Path("test_auth_rules.py").write_text('''
import pytest

NOTES = {1: {"owner": "ada", "title": "plan"}}
TOKENS = {"tok-ada": "ada", "tok-ben": "ben"}

def read_note(token, note_id):
    user = TOKENS.get(token)
    if user is None:
        return 401
    note = NOTES.get(note_id)
    if note is None or note["owner"] != user:
        return 404
    return 200

@pytest.mark.parametrize("token, note_id, expected, why", [
    ("tok-ada", 1, 200, "owner"),
    ("tok-ben", 1, 404, "someone else"),
    (None, 1, 401, "no token"),
    ("forged", 1, 401, "bad token"),
    ("tok-ada", 99, 404, "missing note"),
])
def test_read_rules(token, note_id, expected, why):
    assert read_note(token, note_id) == expected, why
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    pytest.main(["-v", "-p", "no:cacheprovider", "test_auth_rules.py"])
for line in out.getvalue().splitlines():
    if "PASSED" in line or "FAILED" in line:
        print(re.sub(r"\s+\[\s*\d+%\]", "", line).replace("test_auth_rules.py::", ""))