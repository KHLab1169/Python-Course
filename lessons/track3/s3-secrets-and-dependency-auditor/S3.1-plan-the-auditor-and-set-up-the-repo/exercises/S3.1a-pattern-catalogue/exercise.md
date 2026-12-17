# Pattern catalogue

Write regular expressions for six credential formats and test each against clearly fake example values and against harmless look-alikes.

Cover these six: AWS access key IDs (`AKIA...`), GitHub tokens (`ghp_...`), Slack tokens (`xoxb-...`), live Stripe keys (`sk_live_...`), private key blocks, and a password written in quotes in the code. Write `find(text)`, which returns a list of `(rule, matched value)` pairs.

## Hints

- Start from the documented format of each credential: a fixed prefix, then a fixed length and alphabet. Wrap each pattern in \b so it cannot match inside a longer word.
- For the password rule, match the name (password, passwd, secret), an = or :, and then a quoted literal of at least 8 characters. Capture only the value in a group so you can mask it later.
- Keep fake values in a dictionary keyed by rule name and assert that each one is caught by its own rule. Keep look-alikes in a list and assert that none of them match anything. Build fake tokens from pieces so the file itself does not trip other scanners.

## Explanation

Each rule encodes a documented format: prefix, alphabet and length, bounded by \b so it cannot fire inside longer words. Testing against look-alikes is as important as testing against real formats, because false positives are what make teams switch a scanner off. A common mistake is writing fake tokens literally in the test file, which makes your own repository fail the next scanner it meets.

## Checklist

- Write regular expressions for six credential formats and test each against clearly fake example values and against harmless look-alikes
- Every rule has fake examples that match and look-alikes that don't
- No example is a real-looking live key that a push scanner would block
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
