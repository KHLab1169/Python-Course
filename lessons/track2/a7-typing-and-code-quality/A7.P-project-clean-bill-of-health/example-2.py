from dataclasses import dataclass, field
from datetime import date

# Before: def find_member(members, member_id): return members.get(member_id)
#         ... later: find_member(m, "42").name  -> crashes when the id is unknown

@dataclass
class Member:
    id: str
    name: str
    loans: list[str] = field(default_factory=list)

class UnknownMember(LookupError):
    pass

def find_member(members: dict[str, Member], member_id: str) -> Member:
    """Return the member with this id.

    Raises:
        UnknownMember: If no member has this id.
    """
    try:
        return members[member_id]
    except KeyError:
        raise UnknownMember(f"no member with id {member_id!r}") from None

def due_soon(loans: dict[str, date], today: date, days: int = 3) -> list[str]:
    """Return the ISBNs due within ``days`` days, soonest first."""
    return sorted((isbn for isbn, due in loans.items() if 0 <= (due - today).days <= days), key=loans.__getitem__)

members = {"42": Member("42", "Ada")}
print(find_member(members, "42").name)
try:
    find_member(members, "7")
except UnknownMember as error:
    print("UnknownMember:", error)
print(due_soon({"111": date(2026, 11, 22), "222": date(2026, 11, 21), "333": date(2026, 12, 9)}, date(2026, 11, 20)))