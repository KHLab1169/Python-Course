# Examples for A15C.4

## Worked example: Checking manifests before they ship

`check_manifests.py` reads every document in a YAML file and checks each Deployment's containers for four rules: a pinned image tag, a memory request and limit, a readiness probe, and `runAsNonRoot`. The good Deployment passes; the bad one breaks all four rules, and the script exits with 1 so CI fails. It reads YAML with PyYAML's `safe_load_all`, which never runs code from the file.

## Example 1: A Deployment that follows the rules

The greeter `1.1` from A15C.2 (the version with `/readyz`) with requests and limits, a rolling update that never drops below three ready Pods, a non-root security context, an autoscaler between 3 and 10 Pods at 70% CPU (so the Deployment has no `replicas` of its own), and a disruption budget. `readOnlyRootFilesystem` needs somewhere writable for temporary files, so an `emptyDir` volume is mounted at `/tmp`.
