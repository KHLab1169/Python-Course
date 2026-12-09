import json
from dataclasses import asdict, dataclass
from datetime import date

@dataclass
class Loan:
    isbn: str
    member: str
    due: date

def save(loans):
    return json.dumps([asdict(l) | {"due": l.due.isoformat()} for l in loans], indent=1)

def load(text):
    return [Loan(d["isbn"], d["member"], date.fromisoformat(d["due"])) for d in json.loads(text)]

loans = [Loan("111", "ada", date(2026, 11, 15)), Loan("222", "ben", date(2026, 11, 30))]
text = save(loans)
print(text)
back = load(text)
print(back == loans, back[0].due - date(2026, 11, 1))