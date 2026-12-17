# Alerts without noise

Send alerts to the console and to a webhook URL (Slack or Discord style JSON). Suppress duplicates for the same IP and rule within a cooldown period, and never alert on allowlisted addresses.

Write `AlertSink(webhook_url=None, cooldown_seconds=600, allowlist=())`. Its `handle(alert)` returns `True` if the alert was sent and `False` if it was held back. An alert has `rule`, `ip`, `time` and `detail`, and the allowlist has addresses and networks such as `192.0.2.0/24`.

## Hints

- Keep a dictionary from (ip, rule) to the time of the last alert you sent, and compare the new alert's time against a cooldown.
- Use urllib.request with a JSON body; send both "text" (Slack) and "content" (Discord) so one payload works for either.
- Catch OSError around the webhook call and log it: a monitoring tool must keep running when the chat service is down.

## Explanation

Using the alert's own timestamp for the cooldown makes the behaviour identical for live logs and replayed ones, which is what makes it testable. The allowlist uses ipaddress networks, so one line covers a whole home subnet. A local http.server in the test proves the webhook payload without any external service. A common mistake is using wall-clock time for cooldowns, which breaks replay tests.

## Checklist

- Send alerts to the console and to a webhook URL (Slack or Discord style JSON)
- The cooldown uses the alert's own time, so replayed logs behave like live ones
- A webhook that is down doesn't stop the watcher
- Suppress duplicates for the same IP and rule within a cooldown period, and never alert on allowlisted addresses
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
