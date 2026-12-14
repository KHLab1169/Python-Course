# Examples for A15C.2

## Worked example: Probes and SIGTERM, watched from outside

`server.py` is a small app using only the standard library, so you can see every step. It takes one second to warm up: live straight away, ready only after. On SIGTERM it turns not ready at once, keeps answering during a short drain, and then exits with 0. `watch.py` starts it, polls `/healthz` and `/readyz` the way the kubelet would, sends SIGTERM, and prints each change it sees. During the drain, `/healthz` still says ok, so Kubernetes wouldn't restart the container while it's shutting down on purpose.

## Example 1: The probes in a Deployment

The container part of the greeter Deployment from A15C.1, with all three probes and a graceful shutdown. The image is `greeter:1.1`: the greeter with a `/readyz` route added, like the one in this lesson's exercise. The 1.0 image only has `/healthz`, so with it the readiness probe would never pass and no Pod would become ready. The startup probe allows up to 30 × 2 = 60 seconds to start; after that, liveness and readiness take over. `preStop` sleeps 5 seconds so the Service has time to remove the Pod before SIGTERM arrives, and the grace period leaves room for the slowest request on top.
