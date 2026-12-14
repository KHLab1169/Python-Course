# Lesson A15B.1's original app.py, scanned the way a CI gate does.
bandit -q -ll -ii -f custom --msg-template "{relpath}:{line}: {test_id} [{severity}/{confidence}] {msg}" app.py
echo $?
ruff check --select S --output-format concise app.py
echo $?
