# Description:
#   Members borrow books from the library. Each book has a title and an
#   author. A loan records which member borrowed which book and when it is
#   due. Members return books, and the library can list overdue loans.
#
# Nouns -> classes:     Library, Member, Book, Loan
# Verbs -> methods:     borrow, return_book, list_overdue
# Details -> attributes: title, author, due date

from datetime import date, timedelta


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


class Member:
    def __init__(self, name):
        self.name = name


class Loan:
    def __init__(self, member, book, due):
        self.member = member
        self.book = book
        self.due = due


class Library:
    def __init__(self):
        self.books = []
        self.loans = []

    def add_book(self, book):
        self.books.append(book)

    def borrow(self, member, book, today, days=14):
        loan = Loan(member, book, today + timedelta(days=days))
        self.loans.append(loan)
        return loan

    def return_book(self, book):
        self.loans = [loan for loan in self.loans if loan.book is not book]

    def list_overdue(self, today):
        return [loan for loan in self.loans if loan.due < today]


library = Library()
dune = Book("Dune", "Frank Herbert")
library.add_book(dune)
ana = Member("Ana")
library.borrow(ana, dune, date(2026, 10, 1))
for loan in library.list_overdue(date(2026, 10, 31)):
    print(f"{loan.member.name} is late returning {loan.book.title}.")