# Greetings module

Move your greet function into greetings.py and import it from another script. Add test code that runs only when greetings.py is run directly.

## Hints

- Cut the greet function out of your old script and paste it into a new file called greetings.py. The other script then needs one import line at the top.
- After importing, call the function with the module name in front: greetings.greet("Ada"). Both files must be in the same folder.
- Put a few test calls at the bottom of greetings.py inside if __name__ == "__main__": so they run only when greetings.py itself is started.

## Explanation

Importing a module runs the whole file once, so any loose test code would also run inside hello_app.py. The if __name__ == "__main__" check keeps tests out of the way. A common mistake is naming your file after a standard module, such as random.py, which then hides the real one.
