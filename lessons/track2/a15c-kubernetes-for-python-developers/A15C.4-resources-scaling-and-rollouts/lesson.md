# Resources, scaling and rollouts

Tell Kubernetes how much CPU and memory each container needs, scale on load, roll out a new version without downtime and roll it back, run containers without root, and check manifests for these rules automatically before they reach a cluster.

## Idea

**Requests and limits.** Each container can **request** CPU and memory: the scheduler only places a Pod on a node with that much free, so requests are what you're guaranteed. A **limit** is the most it may use. Going over the CPU limit only slows the container down (it's throttled); going over the memory limit kills it (`OOMKilled`) and it restarts. For a Python web app, set a memory request and limit from what you measured under load, plus headroom, and a CPU request; many teams leave out the CPU limit to avoid needless throttling.

**Scaling.** `replicas` sets a fixed number of Pods. A **HorizontalPodAutoscaler** changes it for you: with `averageUtilization: 70` it adds Pods when the average CPU use passes 70% of the request, and removes them when load drops. It only works if requests are set, and only for stateless apps: anything kept in a Pod's memory or files is lost when the Pod is removed. It reads CPU use from **metrics-server**, which kind doesn't include: without it the autoscaler shows its target as `<unknown>` and never scales. And leave `replicas` out of a Deployment the autoscaler manages, or every `kubectl apply` resets the count.

**Rollouts.** Changing the image tag starts a **rolling update**: new Pods are created, and old ones are removed only as new ones become ready. `maxSurge` (how many extra Pods may exist during the update) and `maxUnavailable` (how many may be missing) control the pace; `maxUnavailable: 0` with a readiness probe means there's never less capacity than planned. `kubectl rollout status deployment/greeter` waits for the end; `kubectl rollout undo` goes back to the previous version. A Deployment with an app that can't share its data between copies (like SQLite in a file) uses `strategy: Recreate`: the old Pod stops before the new one starts.

**Run as little as possible.** A `securityContext` with `runAsNonRoot: true`, `allowPrivilegeEscalation: false` and `readOnlyRootFilesystem: true` means a compromised app can do much less. A **PodDisruptionBudget** (`minAvailable: 1`) stops a node maintenance from taking every copy down at once.

**Check it before it ships.** These rules are easy to forget in one of many YAML files, and easy to check: parse the YAML and look. Tools such as kube-linter and Kubernetes' own admission policies do it for real clusters; this lesson writes a small checker in Python, which can run in CI like the security checks in A15B.4.

## How

- `resources: {requests: {cpu: 100m, memory: 128Mi}, limits: {memory: 256Mi}}` (100m is a tenth of a CPU).
- `kubectl top pods` (with metrics-server) shows real use; measure under load before choosing numbers.
- `kind: HorizontalPodAutoscaler`, `apiVersion: autoscaling/v2`, with `minReplicas`, `maxReplicas` and a CPU target.
- `strategy: {type: RollingUpdate, rollingUpdate: {maxSurge: 1, maxUnavailable: 0}}`, or `type: Recreate`.
- `kubectl set image deployment/greeter greeter=greeter:1.1` or edit the YAML; `kubectl rollout status`, `kubectl rollout undo`.
- `securityContext: {runAsNonRoot: true, allowPrivilegeEscalation: false, readOnlyRootFilesystem: true}`.
- `yaml.safe_load_all` reads every document in a multi-document YAML file.

## Common mistakes

**No memory limit.** One leaking Pod can use a whole node's memory and get other Pods evicted. Set a limit from measurements.

**Autoscaling a Deployment without requests.** The autoscaler has nothing to compute a percentage of, and does nothing.

**Several replicas of an app that writes to a local SQLite file.** Each Pod gets its own database, and data seems to appear and vanish depending on which Pod answers. Use one replica with `Recreate`, or a real database server.

**Rolling out without a readiness probe.** Old Pods are removed as soon as new ones start, ready or not.

## Key points

- Requests reserve, limits cap; memory over the limit is killed, CPU over the limit is throttled.
- The autoscaler needs requests and stateless Pods.
- Rolling updates replace Pods as new ones become ready; `rollout undo` goes back.
- Non-root, no privilege escalation, a read-only file system; a disruption budget for several replicas.
- Check manifests automatically, before they reach the cluster.
