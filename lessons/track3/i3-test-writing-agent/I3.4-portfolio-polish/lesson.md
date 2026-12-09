# Portfolio polish

Show results people can trust.

## Idea

To make the agent's results trustworthy, show them like a benchmark. Choose a set of real modules of varying difficulty (a pure function library, a parser, something with I/O and time), run the agent on each with fixed settings, and record **coverage**, **mutation score**, **steps**, **tokens and cost**, and the share of generated tests rejected by the guards. Run each several times, because agent behaviour varies, and report the median with the range.

Present the results as a table in the README, with a short **failure analysis**: where did the agent struggle (code with hidden state, randomness, external services) and why. Compare with a simple baseline, such as a single prompt with no loop, so readers can see what the loop and guards add. Include one **example transcript** (from the step log) showing the agent reading coverage output, writing a boundary test and improving its score: it makes the mechanism concrete.

Finally, package it: a CLI (`testagent src/pricing.py --target 90 --max-steps 12`), a fake-model mode so anyone can run the pipeline without an API key, CI that tests the harness itself, and the safety design written down. Honest limits (it writes tests for existing behaviour and can lock in bugs; humans must review the expected values) complete a project that demonstrates both AI engineering and QA judgement.

## How

- Benchmark modules of varying difficulty; fixed settings; several runs each.
- Metrics: coverage, mutation score, steps, tokens/cost, rejection rate; median and range.
- Baseline: one-shot prompt without the loop.
- README: results table, failure analysis, example transcript, safety design, limits.
- CLI with a fake-model mode; CI for the harness.

## Common mistakes

**One lucky run reported as the result.** Agents vary. Run several times and report medians with ranges.

**No baseline.** Readers cannot tell what the agent loop adds.

**Hiding failures.** A failure analysis shows judgement and is more convincing than perfect numbers.

## Key points

- Benchmark on varied real modules, several runs each, with medians and ranges.
- Report coverage, mutation score, steps, cost and a one-shot baseline.
- Explain failures and show an example transcript.
- Package with a CLI, fake-model mode, CI and a written safety design.
