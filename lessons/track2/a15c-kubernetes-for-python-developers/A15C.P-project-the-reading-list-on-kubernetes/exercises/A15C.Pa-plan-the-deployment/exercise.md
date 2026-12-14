# Plan the deployment

Write a deployment plan for the reading list app in a text file: every Kubernetes object you'll create and what it's for; how many replicas and which update strategy, and why the app's storage decides that; how migrations run; which probe uses which route; where each setting and the secret key come from; and the exact order of commands from an empty kind cluster to a passing smoke test. End with what would change if the app moved to PostgreSQL.

## Hints

- Start from the app's state: where does it keep data, and can two copies share it?
- The Secret isn't a file in the repository; write down the command that creates it.
- The init container needs the same image, the same settings and the same volume as the app.
- With PostgreSQL, think about replicas, strategy, the PVC, and the autoscaler.

## Explanation

The plan makes the one hard decision explicit: SQLite on a volume means a single replica with Recreate and a few seconds of downtime per update, and that's acceptable for this app as long as it's a known choice. Writing the order of commands turns into the README and the CI job later. The PostgreSQL section shows you know the trade-off and how to remove it.

## Checklist

- Every object and its purpose
- Replicas and strategy, justified by the storage
- Migrations, probes, settings and the secret
- The order of commands, and the PostgreSQL changes
