# Milestone two: core features

Build the heart of the spec in vertical slices.

## Idea

With the skeleton in place, build the core features as **vertical slices**: each slice delivers one user-visible capability through every layer (schema change, logic, API, page, tests) and is finished, merged and deployed before the next begins. "Reject overlapping shifts" is a slice; "write all the database models" is not. Slices keep the system working at all times, show steady visible progress, and expose problems while they are small.

Work each slice the same way. Start from its **done criteria** in the spec and turn them into failing tests (acceptance tests at the API or browser level, unit tests for the rules), then implement until green, refactor, and open a **pull request** even if you work alone: the diff review and CI run catch mistakes, and the PR history documents your decisions for anyone evaluating the project.

Keep a short **changelog** and a visible board (issues or a simple list: to do, doing, done). When a slice turns out bigger than expected, split it rather than letting it drag on; when something new comes up, write it down as a future slice instead of slipping it into the current one. Order slices by value and risk: the features that make the project worth showing come first.

## How

- One slice = one user-visible capability, through every layer, merged and deployed.
- Done criteria → failing tests → code → refactor → PR → merge → deploy.
- Small PRs with clear descriptions; CI must be green.
- Split slices that grow; park new ideas as future slices.
- Keep a changelog and a simple board.

## Common mistakes

**Horizontal layers instead of slices.** Nothing works until everything works.

**Slices that never finish.** Split them; a slice should take days, not weeks.

**Sneaking extra features into a slice.** Write them down for later.

## Key points

- Build vertical slices: one capability through every layer, merged and deployed.
- Done criteria become tests before the code.
- Small PRs with clear descriptions, even when working alone.
- Split slices that grow; order by value and risk.
