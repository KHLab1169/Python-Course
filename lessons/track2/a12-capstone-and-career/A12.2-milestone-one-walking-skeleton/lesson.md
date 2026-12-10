# Milestone one: walking skeleton

The thinnest end-to-end slice, tested and deployed.

## Idea

The first milestone is a **walking skeleton**: the thinnest possible version of the system that works **end to end**, through every layer, and is tested and deployed. For the shift board, that might be one page that lists shifts read from the database through the API, with one test at each level, a CI pipeline, and a running deployment. It does almost nothing useful yet, and that is the point.

Building the skeleton first flushes out the integration problems (configuration, database connections, packaging, deployment, CI) while the code is still tiny and the problems are cheap to fix. Every later feature is then a matter of adding flesh to bones that already connect, rather than discovering at the end that the pieces do not fit together. It also gives you something to show from the first week.

The skeleton's checklist: repository with README and licence; project structure and `pyproject.toml`; settings from the environment; the database schema created by a migration; one route that reads and returns data; one page that shows it; one unit test, one API test and one browser test; CI running lint, types and tests; a Dockerfile; and a deployment you can open in a browser. Commit in small steps along the way.

## How

- Pick one tiny vertical slice that touches every layer.
- Set up repo, structure, settings, CI and deployment around it, before features.
- One test per level: unit, API, browser.
- Deploy early, even if it is ugly; automate deployment if you can.
- Stop when it works end to end; resist adding features yet.

## Common mistakes

**Building features layer by layer** (all models, then all routes, then all pages). Integration problems surface last, when they are expensive.

**Postponing deployment to the end.** Deployment always has surprises. Do it in week one.

**Letting the skeleton grow features.** Finish the slice, then move on.

## Key points

- A walking skeleton is a thin end-to-end slice, tested and deployed.
- It surfaces integration problems early, when they are cheap.
- Set up CI, configuration and deployment around the first slice.
- Features come later, as flesh on working bones.
