class Member:
    count = 0

    def __init__(self, name):
        self.name = name
        count = Member.count + 1


for name in ["Ana", "Ben", "Cy"]:
    Member(name)
print(Member.count)
