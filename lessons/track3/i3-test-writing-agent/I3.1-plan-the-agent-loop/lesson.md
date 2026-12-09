# Plan the agent loop

Define the tools, the stopping rules and how generated code runs safely in its own folder with time limits.

## Idea

The third AI project is a **test-writing agent**: given a Python module, it writes pytest tests, runs them, reads the results and improves the tests until coverage reaches a target or it runs out of attempts. Agents are language models in a **loop with tools**, and this project shows you can build one that is safe, bounded and measurable.

Planning starts with the **tools** the model may call: `read_source(path)` to see the code under test, `write_test(path, content)` to save a test file (only inside a scratch folder), `run_tests()` to execute pytest with coverage and return a summary, and `finish(reason)`. Each tool has a strict input schema and returns concise, structured results; an agent drowning in 3,000 lines of pytest output makes worse decisions.

Then the **stopping rules**: stop when the target is met (say 90% line coverage with all tests passing), after a maximum number of steps, after a token or cost budget, or when progress stalls for two iterations. And **safety**: generated code is untrusted. Run it in its own temporary folder, as a separate process with a **time limit**, without network access or secrets in its environment, ideally in a container. An infinite loop or `rm -rf` in generated tests must never affect your machine.

## How

- Tools: read_source, write_test, run_tests, finish; strict schemas; concise results.
- Stop on target reached, max steps, budget exhausted, or no progress.
- Run generated tests with `subprocess.run([...], timeout=..., cwd=scratch, env=minimal)`.
- Never pass API keys or secrets into the test process's environment.
- Prefer a container or sandbox for extra isolation; log every tool call.

## Common mistakes

**Running generated code in your own process or environment.** One bad test can hang, leak secrets or delete files. Use a sandboxed subprocess.

**Unbounded loops.** Costs explode. Set step, budget and no-progress limits.

**Dumping full tool output into the context.** The model gets confused. Return concise summaries.

## Key points

- An agent is a model in a loop with tools.
- Define tools with strict schemas and concise results.
- Stop on target, step limit, budget, or stalled progress.
- Run generated code in a separate process with a timeout, scratch folder and no secrets.
