# Composition rewrite

Refactor a deep inheritance tree into small objects that hold each other. Write one paragraph on why.

## Hints

- Start from a tree where every combination needs its own class, such as CsvReport, EmailedCsvReport, MarkdownReport and EmailedMarkdownReport.
- Separate the two things that vary, how a report is formatted and where it is sent, into small objects with one method each.
- Report then receives a formatter and a sender in __init__ and its publish method calls both. New formats or destinations no longer need new Report subclasses.

## Explanation

Each part now has one reason to change: formatters change when output formats do, senders when destinations do. Report does not care which concrete classes it gets, only that they have format and send, which is duck typing and the idea behind Protocols in lesson 4.5. Two formats and two destinations need four small classes instead of four combined subclasses, and the gap widens with each new option.

## Checklist

- Refactor a deep inheritance tree into small objects that hold each other
- Formatting and sending are separate small objects, and Report receives one of each in __init__
- Adding a new format or destination needs one new class, not one per combination
- Write one paragraph on why
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
