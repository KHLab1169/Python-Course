class Member:
    count = 0                     # class attribute: one value for everyone
    club = "Chess"

    def __init__(self, name):
        self.name = name          # instance attribute: one per member
        Member.count += 1

a = Member("Ada")
b = Member("Ben")
print(Member.count, a.count, b.count)

b.club = "Go"                     # creates an instance attribute on b only
print(a.club, b.club, Member.club)
print(vars(a), vars(b))