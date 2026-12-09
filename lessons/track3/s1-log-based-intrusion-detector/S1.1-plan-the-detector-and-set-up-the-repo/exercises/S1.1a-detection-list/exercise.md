# Detection list

Write DETECTIONS.md listing the patterns you will flag (repeated failed SSH logins, many usernames from one address, bursts of 404 or 401 responses), with an example log line for each and the signal your detector uses.

## Hints

- Open your own /var/log/auth.log (or journalctl -u ssh) and an nginx access log and copy a few real lines for each pattern.
- For each row write three things: the pattern's name, one example line, and the measurable signal (a count, a time window, a field).
- Add a short section on false positives you expect from your own behaviour, and one on what the tool will deliberately not do.

## Explanation

Writing the detections down first keeps the code honest: every rule you build later maps to one row, and every threshold is a number you can test. The examples use documentation IP ranges so the file is safe to publish. A common mistake is skipping the false-positive section; that is exactly what an interviewer asks about.

## Checklist

- Write DETECTIONS.md listing the patterns you will flag (repeated failed SSH logins, many usernames from one address, bursts of 404 or 401 responses), with an example log line for each and the signal your detector uses
- You could explain each point out loud to someone else
