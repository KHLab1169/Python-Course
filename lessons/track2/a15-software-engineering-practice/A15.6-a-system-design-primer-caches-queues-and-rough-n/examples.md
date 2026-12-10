# Examples for A15.6

## Worked example: Back-of-the-envelope numbers for a service

System design starts with rough numbers: 8 million requests a day sounds huge but averages under 100 a second, and a peak factor and one measured number per server tell you how many machines that is. The cache sum shows why a 90% hit rate matters twice: reads get about eight times faster and the database sees a tenth of the traffic. Being roughly right quickly is the skill; precision comes from load tests.

## Example 1: Cache-aside: read through a cache, invalidate on write

This is the cache-aside pattern used with Redis and Memcached: read the cache first, fall back to the database on a miss, and delete the cached entry when the data changes. One hundred reads cost one database query. Forgetting the invalidation line is the classic bug: users see old data until the entry expires.

## Example 2: A queue with retries and idempotent jobs

The web request only has to put a job on the queue, so it stays fast even when the mail server is slow. A failed job goes back on the queue and succeeds later, and because the job checks whether it already ran, the duplicate email-1 is harmless. Real systems use Celery, RQ or a cloud queue, with a limit on retries and a dead-letter queue for jobs that keep failing.
