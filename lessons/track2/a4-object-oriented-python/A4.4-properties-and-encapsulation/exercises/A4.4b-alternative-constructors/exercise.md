# Alternative constructors

Add @classmethod from_string('3h20m') and a @staticmethod helper to a Duration class.

## Hints

- Store a single number, total minutes, in the instance. Everything else is computed from it.
- In from_string, use re.fullmatch with optional hour and minute groups such as (?:(\d+)h)?(?:(\d+)m)?, then call cls(hours * 60 + minutes).
- A @staticmethod helper that formats minutes as '3h20m' does not need self or cls; reject strings that match nothing, like '' or 'abc'.

## Explanation

A classmethod receives the class as cls, so cls(...) also builds the right type for any subclass, which is why alternative constructors use it instead of hard-coding Duration(...). The staticmethod needs neither the class nor an instance; it lives on the class only because it belongs with the concept. The any(m.groups()) check matters because both groups are optional, so an empty string would otherwise match.
