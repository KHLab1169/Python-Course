# Plan the app

Before writing code, write a plan for the reading list app in a text file. List the two models with their columns and constraints; every route with its method, who may use it, what it does on success and what it answers on each kind of failure; the book rules, including the ones that involve two fields; and the tests you'll write at each level (rules, routes, access and ownership, stored data), with one line each on why that level.

## Hints

- Every route that takes a book id needs the same answer for a missing book and someone else's book.
- Which responses redirect, and which come back with 400 and the form? Decide once, for all forms.
- Uniqueness per person is a rule about the database too: write down where you'll enforce it.

## Explanation

A plan this size takes half an hour and saves hours: the routes table becomes the access-rule test table, the rules list becomes the unit tests, and decisions such as 404 for other people's books are made once instead of differently in each route. Writing down where each rule is enforced (rules.py, the route, or the database) shows gaps before they're bugs.

## Checklist

- Models with columns and constraints
- Every route: method, access, success and each failure
- The book rules, including the two-field ones
- Tests per level, with the reason for each level
