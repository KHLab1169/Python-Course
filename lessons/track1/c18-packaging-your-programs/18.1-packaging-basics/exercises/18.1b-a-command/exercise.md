# A command

Add a console script so typing greet in a terminal runs your program.

## Hints

- Put the command-line code in a function called main() in a new module, for example src/greetings/cli.py.
- Add a [project.scripts] table to pyproject.toml: greet = "greetings.cli:main" means 'the greet command calls main() in greetings.cli'.
- Run pip install -e . again so pip creates the command, then type greet Ada.

## Explanation

When pip installs the package it creates a small greet program in the environment's bin (or Scripts) folder that imports greetings.cli and calls main(). The command only exists after reinstalling, which is the step people most often forget. The name before = is what users type, so pick something short and unlikely to clash.

## Checklist

- Add a console script so typing greet in a terminal runs your program
