# Interviews for QA leadership: strategy, metrics and your stories

Present a test strategy on one page, choose quality metrics that drive decisions rather than vanity numbers, and turn your projects and experience into short STAR stories.

## Idea

Leadership interviews (QA lead, manager, head of quality) ask different questions: "how would you set up testing for a new product?", "what metrics do you report?", "tell me about a time you...". They are looking for **judgement**: risk-based priorities, clear trade-offs and decisions backed by data.

A **one-page test strategy** shows that judgement quickly: scope and what is out of scope, the riskiest areas and why they come first, the test levels with rough proportions (many fast unit tests, fewer API tests, a few end-to-end journeys), what runs on every pull request and what runs nightly, environments and test data, the metrics you will report, and the conditions that would stop a release. Agreeing on stop-the-release criteria before the deadline pressure starts is one of the most valuable things a QA lead does.

Choose **metrics that drive decisions**: defect escape rate (found after release versus before), time to fix escaped defects, flaky-run rate (can we trust the pipeline?), feedback time on pull requests, and mutation score on critical code. Counts of test cases or hours spent are activity, not quality. Finally, prepare **STAR stories** (Situation, Task, Action, Result) for the recurring themes: an automation win, an incident you led, growing people, a disagreement, a failure you learned from. Keep situation and task short, spend the time on what you did, and end with a number.

## How

- Strategy on one page: scope, risks, levels, pipeline, environments, metrics, stop criteria.
- Metrics: escape rate, time to fix escapes, flaky rate, feedback time, mutation score.
- Every metric should lead to a decision or a question.
- STAR: short situation and task, detailed action, measurable result.
- Prepare one story per theme and practise them out loud.

## Common mistakes

**Reporting activity as quality.** Test counts and hours do not show whether users are protected.

**Strategies that try to test everything equally.** Prioritise by risk and say what you will not test.

**Stories without a result.** End every STAR story with a measurable outcome.

## Key points

- Leadership interviews test judgement and trade-offs.
- One page: scope, risks, levels, pipeline, metrics, stop criteria.
- Metrics should drive decisions, not decorate reports.
- STAR stories with numbers, practised out loud.
