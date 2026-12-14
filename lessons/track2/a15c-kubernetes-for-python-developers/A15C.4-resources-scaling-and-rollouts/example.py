# pip install pyyaml, then run: python try_it.py
# --- check_manifests.py ---
import sys

import yaml


def containers(doc):
    return doc.get("spec", {}).get("template", {}).get("spec", {}).get("containers", [])


def problems(docs):
    found = []
    for doc in docs:
        if not doc or doc.get("kind") != "Deployment":
            continue
        name = doc["metadata"]["name"]
        pod = doc["spec"]["template"]["spec"]
        if not pod.get("securityContext", {}).get("runAsNonRoot"):
            found.append(f"{name}: set securityContext.runAsNonRoot: true")
        for c in containers(doc):
            where = f"{name}/{c['name']}"
            image = c.get("image", "")
            if ":" not in image.rsplit("/", 1)[-1] or image.endswith(":latest"):
                found.append(f"{where}: pin the image to a version tag, not {image!r}")
            resources = c.get("resources", {})
            if "memory" not in resources.get("requests", {}) or "memory" not in resources.get("limits", {}):
                found.append(f"{where}: set a memory request and limit")
            if "readinessProbe" not in c:
                found.append(f"{where}: add a readinessProbe")
    return found


def main(paths):
    found = []
    for path in paths:
        with open(path) as f:
            found += [f"{path}: {p}" for p in problems(yaml.safe_load_all(f))]
    print("\n".join(found) or "all manifests pass")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
# --- good.yaml ---
apiVersion: apps/v1
kind: Deployment
metadata: {name: greeter}
spec:
  selector: {matchLabels: {app: greeter}}
  template:
    metadata: {labels: {app: greeter}}
    spec:
      securityContext: {runAsNonRoot: true}
      containers:
        - name: greeter
          image: registry.example.com/greeter:1.1
          resources: {requests: {cpu: 100m, memory: 128Mi}, limits: {memory: 256Mi}}
          readinessProbe: {httpGet: {path: /readyz, port: 8000}}
---
apiVersion: v1
kind: Service
metadata: {name: greeter}
spec: {selector: {app: greeter}, ports: [{port: 80, targetPort: 8000}]}
# --- bad.yaml ---
apiVersion: apps/v1
kind: Deployment
metadata: {name: worker}
spec:
  selector: {matchLabels: {app: worker}}
  template:
    metadata: {labels: {app: worker}}
    spec:
      containers:
        - name: worker
          image: worker:latest
          resources: {requests: {cpu: 500m}}
# --- try_it.py ---
from check_manifests import main

print("exit code:", main(["good.yaml"]))
print("exit code:", main(["bad.yaml"]))
