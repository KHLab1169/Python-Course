# Examples for A15B.P

## Worked example: The paste app and its tests

`paste.py` is the app to audit; `test_paste.py` checks that it works, and all four tests pass. That's the point: working, tested code can still be badly insecure, because nobody tested what an attacker would send. Save both files, `pip install flask pytest`, and run `pytest -v`. Don't deploy this app anywhere.
