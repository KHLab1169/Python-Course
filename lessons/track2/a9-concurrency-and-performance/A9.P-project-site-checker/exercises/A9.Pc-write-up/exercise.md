# Write-up

A short report on tradeoffs and what surprised you.

## Hints

- Open with the setup: number of URLs, what they do, concurrency level, Python version and machine. Without it, nobody can compare your numbers with theirs.
- Present the table, then one paragraph per version on what it costs in code, dependencies and risk, not only in seconds.
- End with what surprised you and a recommendation for this tool.

## Explanation

A useful write-up lets a reader repeat the experiment and reach a decision. Here, threads and asyncio perform almost the same at 20-way concurrency, so the recommendation rests on code simplicity, with a stated condition for switching to asyncio. Recording the false timeouts caused by the test server is worth it: it is the kind of finding that saves the next person an afternoon.

## Checklist

- A short report on tradeoffs and what surprised you
- You could explain each point out loud to someone else
