# Recap: Test-writing agent

## Summary

- Defined tools as JSON schemas and dispatched calls with argument validation and path checks, returning errors to the model as data.
- Ran generated tests in a throwaway copy with a timeout and a stripped environment, and parsed pytest and coverage results.
- Built a provider-neutral agent loop with four explicit stop reasons, tested end to end with a scripted model.
- Fed missed lines and branches back with their source text so the model knows what to test next.
- Guarded quality with AST checks and a mutation tester, and logged tokens and estimated cost per step.

## Functions

| Call | What it does |
| --- | --- |
| Tool schemas (input_schema) | Describing read_file, write_test, run_tests and get_coverage to the model |
| Path.resolve, Path.is_relative_to | Keeping file access inside the project |
| subprocess.run(timeout=...) | Running pytest safely in a separate process |
| shutil.copytree, tempfile | Throwaway project copies for every test run |
| pytest-cov JSON report | Line and branch coverage with missed lines |
| typing.Protocol | One ChatModel interface for the scripted fake and real providers |
| Anthropic Messages API, tool use | The real model behind the agent |
| ast.parse, ast.walk, ast.unparse | Checking generated tests and creating mutants |
| dataclasses | Typed results for runs, agent outcomes, logs and benchmark rows |
| JSON lines | Append-only step and cost logs |

## Next

Pick the two portfolio projects that best match the roles you are applying for, run them on real data, and fill in the CV placeholders with your measured numbers.

## Explore further

- Run the agent on a real open-source library and open a pull request with the best tests.
- Add a tool that runs a single test file, so the model gets faster feedback while iterating.
- Run each test run in a Docker container with no network for real isolation.
- Compare two models or two prompts on the same held-out modules and publish the table.
- Feed surviving mutants back to the model as a second phase after coverage is reached.

## Repository

testpilot-agent

## For your CV

- Built an LLM agent (Python, Anthropic tool use, pytest, coverage.py) that writes and iterates on unit tests until a coverage target is met, reaching [0]% coverage and [0]% mutation score across [N] modules at about $[0.00] per module.
- Designed guardrails for agent-generated code: sandboxed test runs with timeouts, AST checks that reject assertion-free tests, mutation testing to verify test quality, and per-run token and cost logging.
