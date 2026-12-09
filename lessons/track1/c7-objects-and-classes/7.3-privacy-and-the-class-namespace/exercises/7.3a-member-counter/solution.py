class Member:
    count = 0                     # class attribute: shared by every Member

    def __init__(self, name):
        self.name = name          # instance attribute: one per member
        Member.count += 1         # change the class's value, not this member's


for name in ["Ana", "Ben", "Cy"]:
    Member(name)

print(Member.count)               # 3