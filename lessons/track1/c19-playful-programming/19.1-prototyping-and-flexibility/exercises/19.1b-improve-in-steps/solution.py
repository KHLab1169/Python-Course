# todo_v2.py: version 1 after three small improvements, made one at a time.
import json
from pathlib import Path

FILE = Path("todos.json")

# Improvement 1: load what was saved last time...
todos = json.loads(FILE.read_text()) if FILE.exists() else []

def save():
    # ...and save after every change.
    FILE.write_text(json.dumps(todos, indent=2))

while True:
    # Improvement 3: accept "Add", " add " and so on.
    command = input("add, list, done or quit? ").strip().lower()
    if command == "add":
        todos.append(input("What needs doing? "))
        save()
    elif command == "list":
        if not todos:
            print("Nothing to do!")
        for number, item in enumerate(todos, start=1):   # Improvement 3: numbered items
            print(f"{number}. {item}")
    elif command == "done":                              # Improvement 2: mark as done
        number = input("Which number is done? ")
        if number.isdigit() and 1 <= int(number) <= len(todos):
            print("Well done:", todos.pop(int(number) - 1))
            save()
        else:
            print("There is no item with that number.")
    elif command == "quit":
        break
    else:
        print("Unknown command.")

# Sample run (the second time the program starts, the list is still there):
# add, list, done or quit? list
# 1. Buy tea
# 2. Call Grace
# add, list, done or quit? done
# Which number is done? 1
# Well done: Buy tea
# add, list, done or quit? list
# 1. Call Grace
# add, list, done or quit? quit
