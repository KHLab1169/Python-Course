# A system design primer: caches, queues and rough numbers

Sketch how a web service fits together (load balancer, app servers, database, cache, queue), estimate load with rough numbers, and reason about the trade-offs interviewers ask about.

## Idea

**System design** is reasoning about how the parts of a service fit together and what happens as load grows. A typical web system has a **load balancer** in front of several stateless **application servers**, a **database** that holds the truth, a **cache** for expensive or frequent reads, and a **queue** with background **workers** for slow jobs such as sending email. Because the app servers keep no state of their own, you can add more of them (**horizontal scaling**); the database is the hard part, scaled with indexes first, then read replicas, and only later by splitting the data.

Start any design with **rough numbers**: users, requests per second at peak, how much data per day, and how fast responses must be. A day has about 86,400 seconds, so a million requests a day is only about 12 per second. A **cache** (Redis, or an in-process LRU) trades freshness for speed: decide what may be stale and for how long, and how entries are invalidated. A **queue** trades immediacy for reliability: the request returns quickly, the work is retried if it fails, and jobs should be **idempotent** so running one twice does no harm.

Every choice is a trade-off, and saying the trade-off aloud is what interviewers listen for: consistency versus availability when the network fails, latency versus cost, simplicity versus scale. For a junior role nobody expects you to design a global system; they expect you to ask clarifying questions, estimate, draw the boxes, find the bottleneck and explain what you would measure. Prefer the simplest design that meets the numbers: one database and a few app servers handle far more than most people guess.

## How

- Clarify requirements, then estimate: peak requests per second, data size, latency target.
- Draw: client, load balancer, stateless app servers, database, cache, queue and workers.
- Cache what is read often and changes rarely; choose a TTL and an invalidation rule.
- Put slow or failure-prone work on a queue; make jobs idempotent and retry them.
- Find the bottleneck, say the trade-off, and state what you would measure.

## Common mistakes

**Designing before asking about load and requirements.** The numbers decide the design.

**Caching without an invalidation plan.** Stale data is harder to debug than slow data.

**Jobs that are not idempotent.** A retry then sends two emails or charges twice.

**Adding components nobody needs yet.** Each one is more to run, monitor and debug.

## Key points

- Stateless app servers scale out; the database is the hard part.
- Estimate first: requests per second, data size, latency.
- Caches trade freshness for speed; queues trade immediacy for reliability.
- Name the trade-off and what you would measure.
