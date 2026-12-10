# time, random, shelve and json

Dates and times with time and datetime, random numbers and choices, saving objects with shelve, and reading and writing JSON.

## Idea

Four modules cover everyday needs. **time** and **datetime** handle clocks and calendars. `time.time()` gives seconds since 1970, useful for measuring durations. `datetime` gives proper objects: `date(2026, 11, 20)`, `datetime.now()`, and `timedelta(days=14)` for arithmetic, so "two weeks from today" is just `date.today() + timedelta(days=14)`. Format dates as text with `strftime` and read them from text with `strptime`.

**random** makes pseudo-random choices: `randint(1, 6)` for a die, `choice(items)` to pick one, `shuffle(items)` to mix a list in place, `sample(items, k)` for k different items. Calling `random.seed(n)` first makes the sequence repeatable, which is invaluable for testing. (For passwords and security tokens use the `secrets` module instead.)

**json** turns Python data (dictionaries, lists, strings, numbers, True, False, None) into text and back. JSON is the common language of web APIs and settings files, and humans can read it. **shelve** stores Python objects in a file that behaves like a dictionary, which is fine for quick personal scripts that need to remember things between runs.

## How

- `from datetime import date, datetime, timedelta`; subtracting dates gives a `timedelta`; `.days` reads it.
- `d.strftime("%d %B %Y")` formats; `datetime.strptime("20/11/2026", "%d/%m/%Y")` parses.
- `random.seed(n)` for repeatable results; `randint(a, b)` includes both ends.
- `json.dumps(obj, indent=2)` gives text; `json.loads(text)` reads it; `json.dump` and `json.load` work with files.
- JSON turns tuples into lists and needs string keys.
- `shelve.open("name")` gives a dictionary-like object saved to disk; use it in a `with` block.

## Common mistakes

**Comparing dates as strings.** `"9/12/2026" < "10/1/2026"` compares characters, not dates. Parse them into `date` objects first.

**Using `random` for passwords.** Its output can be predicted. Use `secrets.token_urlsafe()` or `secrets.choice`.

**Expecting tuples back from JSON.** They come back as lists. Convert if you need tuples.

**Forgetting that `shuffle` works in place.** `deck = random.shuffle(deck)` sets `deck` to `None`.

## Key points

- `datetime` objects plus `timedelta` do date arithmetic; `strftime` and `strptime` convert to and from text.
- `random.seed` makes random sequences repeatable; use `secrets` for anything security-related.
- `json.dumps` and `json.loads` convert between Python data and readable text.
- `shelve` is a dictionary saved to disk, fine for small personal scripts.
