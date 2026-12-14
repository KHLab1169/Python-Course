# Project: the reading list on Kubernetes

Deploy the reading list app from A10A.P to a kind cluster: plan the objects it needs, write the manifests with probes, configuration, a Secret, storage and a safe update strategy, check them automatically, and prove the deployment works with a smoke test you can also run after every rollout.

## Idea

**The app's needs decide the manifests.** The reading list keeps its data in SQLite, in a file in its instance folder. That one fact shapes the deployment: the file must live on a **PersistentVolumeClaim** so it survives new Pods, and because several Pods can't safely share one SQLite file, the Deployment runs **one replica** with `strategy: Recreate`, so the old Pod stops before the new one starts. That means a few seconds of downtime per update; removing it means moving to a database server such as PostgreSQL, which is the usual next step and worth writing down in the plan.

**Migrations run before the app.** An **init container** runs `flask --app shelf db upgrade` with the same image and volume before the app container starts, so the schema is always current, and a failed migration keeps the new app from starting against a half-migrated database. With `Recreate` the old Pod is already gone by then, so a failed migration means downtime: test migrations before you release, and back up the database first.

**Everything from this chapter.** `/health` from A10A.P checks the database, so it's the readiness probe; liveness needs a route that doesn't touch the database (A15C.2). The secret key comes from a Secret created with `kubectl create secret`, mounted as a file (A15C.3); the cookie setting from a ConfigMap. Resources, a non-root user and the manifest checker from A15C.4 apply too.

**A smoke test closes the loop.** After `kubectl apply`, how do you know it works? A **smoke test** is a short script that checks the deployed app does its main job: the health check answers, the login page loads, and a person can register and add a book. Run it through a port-forward after each rollout, locally or in CI, and roll back if it fails.

## How

- Pa: list the objects, the update strategy and why, and the order of operations.
- Pb: Namespace, ConfigMap, PVC, Deployment (init container, probes, resources, security context, Recreate), Service; the Secret by command.
- Check them with the checker from A15C.4 before applying.
- `kind load docker-image shelf:1.0 --name course`, `kubectl apply -f k8s/`, `kubectl rollout status deployment/shelf -n shelf`.
- Pc: `smoke.py URL` exits 0 when the app works; run it through `kubectl port-forward`.

## Common mistakes

**Two replicas of an app with a SQLite file.** Each Pod would have its own database, or both would write one file. One replica, Recreate, until there's a database server.

**Running migrations in the app container's start command.** When they fail, the container restarts in a loop, and every restart tries again. An init container keeps them separate and blocks the app until they succeed. It still runs once per Pod, so with several replicas the migrations would race: then run them once per release, in a Kubernetes Job, before updating the Deployment.

**Readiness that doesn't check the database, or liveness that does.** Readiness is about dependencies, liveness about the process (A15C.2).

**Declaring victory when the Pod is Running.** Running only means the process started. The smoke test checks that it works.

## Key points

- The app's storage decides replicas and strategy: SQLite means one replica and Recreate.
- An init container runs migrations before the app starts.
- Probes, Secrets as files, a ConfigMap, resources and a non-root user, all checked before applying.
- A smoke test after every rollout proves the app does its job.
