# Find the nouns

Write a short description of a library loan system, pick out the nouns and verbs, and turn them into a skeleton of classes and methods.

## Hints

- Write three or four sentences about the system first. Do not think about code yet.
- Nouns (member, book, loan, library) usually become classes. Verbs (borrow, return, list overdue) become methods. Adjectives and details (title, due date) become attributes.
- Give each class an __init__ that stores its attributes, and put the verbs on the class that owns the data they change. Methods can be very simple for a sketch.

## Explanation

Picking out nouns and verbs is a simple, reliable way to find a first set of classes and methods. Methods go on the class that owns the data they change: the library keeps the loans, so borrowing and listing overdue loans belong to Library. A common mistake is one giant class that does everything; small classes with clear jobs are easier to change later.
