# Choose a track and write the spec

Scope small, define done, and decide what is out.

## Idea

The capstone is a project of your own choosing that shows everything you can do. The most common way capstones fail is **scope**: an idea that sounds modest ("a budgeting app") hides months of work. The cure is a short written **specification** before any code.

A good spec fits on one or two pages. It states the **problem** and who has it, the **users** and their main **user stories** ("As a manager, I can add a shift so the team sees the schedule"), the **must-haves** for version 1, explicit **non-goals** (what you will not build, which protects you from scope creep), the **technical approach** (stack, data model, main components), and a definition of **done** for each feature that someone else could check: "Adding an overlapping shift shows an error and saves nothing" is checkable; "shift management works" is not.

Then estimate, and cut. List the features, give each a rough size, and keep only what fits comfortably in the time you have, roughly half of what you think you can do, because everything takes longer than planned. Choose a track that plays to your goals: a web API with a database, a data pipeline and report, a CLI tool, or a testing-focused project; for a QA career, a project whose test strategy is itself a highlight is a strong choice.

## How

- One-page spec: problem, users, user stories, must-haves, non-goals, approach, done criteria.
- Write done criteria as checkable statements (inputs → visible outcomes).
- List features with rough sizes; cut to fit half your available time.
- Name the risks (unknown libraries, data access) and tackle the riskiest first.
- Keep the spec in the repository and update it when decisions change.

## Common mistakes

**Starting to code without a written spec.** Scope grows invisibly. Write the page first.

**Vague done criteria.** You never know when to stop. Make them checkable.

**Planning for 100% of your time.** Everything takes longer. Plan for half.

## Key points

- A one-page spec: problem, users, stories, must-haves, non-goals, approach, done.
- Non-goals protect the scope as much as goals define it.
- Checkable done criteria become acceptance tests.
- Estimate, then cut to half the available time; tackle risks first.
