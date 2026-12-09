# Alerts without noise

Send alerts to the console and to a webhook URL (Slack or Discord style JSON). Suppress duplicates for the same IP and rule within a cooldown period, and never alert on allowlisted addresses.

## Hints

- Keep a dictionary from (ip, rule) to the time of the last alert you sent, and compare the new alert's time against a cooldown.
- Use urllib.request with a JSON body; send both "text" (Slack) and "content" (Discord) so one payload works for either.
- Catch OSError around the webhook call and log it: a monitoring tool must keep running when the chat service is down.

## Explanation

Using the alert's own timestamp for the cooldown makes the behaviour identical for live logs and replayed ones, which is what makes it testable. The allowlist uses ipaddress networks, so one line covers a whole home subnet. A local http.server in the test proves the webhook payload without any external service. A common mistake is using wall-clock time for cooldowns, which breaks replay tests.

## Checklist

- Send alerts to the console and to a webhook URL (Slack or Discord style JSON)
- Suppress duplicates for the same IP and rule within a cooldown period, and never alert on allowlisted addresses
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
