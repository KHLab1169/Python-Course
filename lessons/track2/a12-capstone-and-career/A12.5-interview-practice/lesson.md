# Interview practice

Algorithms under time pressure and explaining your own work.

## Idea

Technical interviews test two things: solving unfamiliar problems under time pressure, and explaining your own work. Both improve dramatically with deliberate practice.

For **problem solving**, use a consistent process out loud. Restate the problem and ask clarifying questions (input sizes, edge cases, what to return when nothing matches). Work through a small example by hand. Describe a straightforward solution first, with its complexity, then improve it: most interview problems yield to a handful of patterns (a dictionary for lookups, two pointers on sorted data, a sliding window, a stack, breadth-first search, sorting first). Write clean code, then **test it yourself** with your example and the edge cases, before the interviewer does. Talking through your reasoning matters as much as the final answer.

For **your own work**, prepare stories using **STAR**: Situation, Task, Action, Result. For each project (your capstone, past QA work), know the problem, your specific contribution, a hard decision and its trade-offs, something that went wrong and what you learned, and a measurable result. Practise explaining your capstone's architecture in two minutes with a diagram, and be ready to go deeper anywhere: "why SQLite?", "how did you test the tip split?", "what would break at ten times the load?".

## How

- Clarify → example by hand → brute force with complexity → optimise → code → test edge cases.
- Know the patterns: hash map, two pointers, sliding window, stack, BFS/DFS, sort first, binary search.
- Always state time and space complexity.
- Prepare 4–6 STAR stories; include a failure and a trade-off.
- Two-minute architecture explanation of your capstone, with a diagram.
- Practise timed (30–45 minutes) and out loud.

## Common mistakes

**Coding immediately.** Clarify and work an example first; it prevents solving the wrong problem.

**Silence while thinking.** Interviewers grade your reasoning. Think out loud.

**Vague project stories.** Prepare specific STAR stories with your own actions and measurable results.

## Key points

- A repeatable process: clarify, example, brute force, optimise, code, test.
- A small set of patterns solves most problems; always state complexity.
- Test your own code with edge cases before being asked.
- STAR stories and a two-minute architecture pitch for your projects.
