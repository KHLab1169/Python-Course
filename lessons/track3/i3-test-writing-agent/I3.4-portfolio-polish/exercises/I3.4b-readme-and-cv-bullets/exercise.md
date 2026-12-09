# README and CV bullets

Write the README with the benchmark table and safety notes, and two CV bullets.

## Hints

- Lead with one sentence on what the agent does and the benchmark table from a real run, stating the model and date.
- Explain the loop with a Mermaid diagram, then a safety section: tests run in a copy with a timeout and a stripped environment, the agent cannot edit the module, and it should run in a container for untrusted code.
- For the CV bullets, combine the agent design with measured results, for example coverage and mutation score across N modules at an average cost per module.

## Explanation

Putting mutation score next to coverage in the headline table shows you know coverage alone can be gamed, which is exactly the judgement a QA background brings to AI work. The safety section answers the first question any reviewer has about an agent that runs code. A common mistake is publishing scripted-demo numbers; fill the table from a real run and state the model and date so the result can be reproduced.

## Checklist

- Write the README with the benchmark table and safety notes, and two CV bullets
- You could explain each point out loud to someone else
