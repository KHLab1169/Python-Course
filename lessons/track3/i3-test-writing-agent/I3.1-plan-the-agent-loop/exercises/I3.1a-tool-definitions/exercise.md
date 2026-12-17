# Tool definitions

Define read_file, write_test, run_tests and get_coverage as tool schemas with a dispatcher that validates arguments.

Put the schemas in a list `TOOLS`, each with `name`, `description` and `input_schema`. Write `ToolBox(root, run_tests, get_coverage)`, where the last two are functions that return a dictionary. Its `dispatch(name, args)` returns the result: `read_file(path)` gives `{"content": ...}`, and `write_test(name, content)` writes in the folder `tests` and only accepts names like `test_calc.py`. Every problem, a path outside `root` included, comes back as `{"error": "..."}`.

## Hints

- Describe each tool as a dict with name, description and input_schema (a JSON Schema object), the format the Anthropic and OpenAI tool APIs both understand.
- Before calling anything, check the tool exists, required arguments are present, there are no extras, and each value has the declared type. Return {"error": ...} instead of raising, so the model can read the problem and try again.
- Resolve every path against the project root and refuse anything outside it with Path.is_relative_to. Only allow test files named test_*.py inside tests/.

## Explanation

The schema list is what the model sees, and the dispatcher enforces it, because models do sometimes send missing, extra or wrongly typed arguments. Returning errors as data lets the model correct itself instead of crashing the run. Resolving paths before checking them is what blocks ../ tricks. A common mistake is letting the agent write anywhere, including conftest.py or the module under test, which lets it make tests pass by changing the code.

## Checklist

- Define read_file, write_test, run_tests and get_coverage as tool schemas with a dispatcher that validates arguments
- Missing, extra and wrongly typed arguments, and an unknown tool, each return an error the model can read
- The dispatcher, not the schema alone, enforces the rules
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
