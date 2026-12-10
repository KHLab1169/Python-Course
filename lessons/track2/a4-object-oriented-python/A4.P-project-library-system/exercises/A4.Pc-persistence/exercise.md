# Persistence

Save and load the whole library as JSON and prove the round trip with an equality check.

## Hints

- Write to_dict, which uses dataclasses.asdict for books and members and turns each Loan's dates into ISO strings, and a classmethod from_dict that reverses it.
- save(path) writes json.dumps(self.to_dict(), indent=2); a load(path) classmethod reads it and calls from_dict.
- Because Library is a dataclass, Library.load(path) == original compares every book, member and loan. Assert that after saving.

## Explanation

JSON has no date type, so dates are written as ISO strings and parsed back; forgetting the reverse step is the usual round-trip bug, and the equality assert catches it immediately. asdict handles the simple records, and Book(**b) rebuilds them because the dict keys match the field names. Writing the whole library in one file is fine at this size; a real system would move to a database, which you will meet in module 10.
