# Portfolio polish

Make the repository easy to understand in two minutes: tests on sample logs, CI on every push, a README with a diagram and demo output, and CV bullets.

## Idea

Portfolio polish makes the project understandable in two minutes and trustworthy in five. A reviewer should see what it does, that it works, and that you build software carefully.

**Tests on sample logs** are the strongest evidence. Keep realistic log files in `tests/data/` and write end-to-end tests that run the whole pipeline (parse, rules, alerts collected in a list) and assert exactly which alerts fire, including the "must not fire" cases. Parametrize over the samples so adding a new scenario is one file and one table row. Add focused unit tests for tricky parts: the year rollover, the window boundary, rotation.

**CI** runs Ruff, mypy and pytest on every push, with the badge in the README. The **README** leads with a one-sentence pitch, a small architecture diagram (log → follower → parser → rules → alerts), an animated GIF or a block of real demo output, installation, configuration, the rules table, and the limitations (it reads logs after the fact, it does not block attackers by itself unless wired to a firewall). Finally, write **CV bullets** that name the problem, the techniques and a measurable result: "Built a log-based intrusion detector in Python (sliding-window rules, rotation-safe file following, webhook alerts); 40 tests, 0 false positives on two weeks of real auth logs."

## How

- `tests/data/*.log` scenarios, each with expected alerts; one parametrized end-to-end test.
- Unit tests for boundaries: exactly-threshold, window edge, year rollover, rotation.
- CI: ruff, mypy --strict, pytest --cov; badge in README.
- README: pitch, diagram, demo output, install, config, rules, limitations.
- CV bullets: problem + techniques + measurable result.

## Common mistakes

**Tests only for helper functions.** Add end-to-end scenarios on realistic logs.

**A README without demo output.** Readers cannot picture it. Show real output.

**CV bullets without results.** Add numbers: tests, false positives, speed.

## Key points

- End-to-end scenario tests on sample logs, including must-not-fire cases.
- CI with lint, types and tests; badge in README.
- README: pitch, diagram, demo output, config, limitations.
- CV bullets name the problem, techniques and measurable results.
