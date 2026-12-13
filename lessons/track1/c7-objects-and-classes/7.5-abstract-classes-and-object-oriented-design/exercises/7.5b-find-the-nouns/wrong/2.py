class Book:
    def __init__(self, title):
        self.title = title


class Member:
    def __init__(self, name):
        self.name = name


class Loan:
    def __init__(self, member, book):
        self.member = member
        self.book = book


loan = Loan(Member("Ana"), Book("Dune"))
print(loan.member.name, "borrowed", loan.book.title)
