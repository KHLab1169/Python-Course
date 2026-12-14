# Health checks and graceful shutdown

Tell Kubernetes when your app is alive and when it's ready for traffic, with liveness, readiness and startup probes, and shut down without dropping requests when Kubernetes sends SIGTERM.

## Idea

Kubernetes can only keep an app healthy if the app says how it's doing. It asks through **probes**: requests (usually HTTP GETs) that the kubelet on each node sends to each container on a schedule.

**Liveness: should this container be restarted?** If the liveness probe fails a few times in a row, Kubernetes kills the container and starts a new one. Answer it from the process alone (`/healthz` returns 200 if the app can answer at all). Never check the database in liveness: when the database has a hiccup, every Pod would be restarted at once, which makes things worse and fixes nothing.

**Readiness: should this Pod get traffic now?** While the readiness probe fails, the Service stops sending requests to the Pod, but nothing is restarted. Answer it with "can I do my job right now": warmed up, connected to the database, not shutting down. During a rollout, Kubernetes waits for new Pods to be ready before removing old ones, so a good readiness check is what makes updates safe.

**Startup: give slow starters time.** A **startup probe** holds off the other two until it first succeeds, so a slow start (loading a model, warming a cache) isn't mistaken for a dead process.

**Shutting down: SIGTERM, then SIGKILL.** To stop a Pod (a rollout, scaling down, a node being drained), Kubernetes sends the container **SIGTERM**, removes the Pod from the Service's endpoints, and waits up to `terminationGracePeriodSeconds` (30 by default) before sending SIGKILL. Those two steps happen at the same time, so for a moment requests can still arrive after SIGTERM. A graceful app, on SIGTERM: marks itself not ready, keeps serving for a few seconds while the endpoints update, finishes the requests in flight, then exits. gunicorn already finishes in-flight requests on SIGTERM; the short delay is usually added with a `preStop` hook (`sleep 5`) or in the app.

## How

- `livenessProbe: httpGet: {path: /healthz, port: 8000}`: process only, no dependencies.
- `readinessProbe: httpGet: {path: /readyz, port: 8000}`: dependencies, warm-up, draining.
- `startupProbe` with `failureThreshold` × `periodSeconds` long enough for the slowest start.
- `periodSeconds`, `timeoutSeconds`, `failureThreshold` tune how quickly each probe reacts.
- `signal.signal(signal.SIGTERM, handler)` in Python; the handler sets a flag, it doesn't exit straight away. Under gunicorn, keep the workers' own handler: call it from yours (`signal.getsignal` returns it), or leave the delay to `preStop`.
- `lifecycle: preStop: exec: {command: ["sleep", "5"]}` and a `terminationGracePeriodSeconds` longer than the slowest request.

## Common mistakes

**Checking the database in the liveness probe.** A database outage restarts every Pod in a loop. Dependencies belong in readiness.

**No readiness probe.** New Pods get traffic before they can answer, and every rollout causes a burst of errors.

**Exiting immediately on SIGTERM.** Requests already routed to the Pod fail. Stop being ready, drain, then exit.

**Probes that do real work.** A readiness check that runs a slow query every five seconds on every Pod becomes the load. Keep probes cheap.

## Key points

- Liveness: restart me if I'm stuck; never depends on other services.
- Readiness: send me traffic only when I can do my job; makes rollouts safe.
- Startup: wait for a slow start before the other probes begin.
- On SIGTERM: not ready, drain, finish in-flight requests, exit before the grace period ends.
