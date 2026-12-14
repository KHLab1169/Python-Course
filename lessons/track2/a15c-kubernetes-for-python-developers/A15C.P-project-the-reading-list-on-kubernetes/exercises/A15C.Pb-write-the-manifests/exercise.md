# Write the manifests

Write the manifests for your plan in a k8s/ folder: the Namespace, ConfigMap, PersistentVolumeClaim, Deployment and Service. The Deployment has one replica with strategy Recreate, an init container that runs the migrations, readiness on /health and liveness and startup on /healthz, the Secret mounted as files with SECRET_KEY_FILE pointing at it, the ConfigMap as environment variables, memory requests and limits, and a non-root security context. The instance folder lives on the volume claim.

Run your checker from A15C.4a on the files and fix everything it reports, then deploy to kind and check the rollout finishes.

## Hints

- create_app needs to read SECRET_KEY_FILE: call the worked example's load_secret_key_file(app) right after app.config.from_prefixed_env(), before the check that refuses the development key.
- The init container and the app container both mount the claim at /app/instance.
- The python:3.12-slim user from A10.5's Dockerfile has a uid you can name in runAsUser; the volume needs fsGroup so that user can write to it.
- kubectl -n shelf get events --sort-by=.lastTimestamp shows why a Pod doesn't start.

## Explanation

Each line of the Deployment answers a decision from the plan: Recreate and one replica because of SQLite, the init container so migrations finish before gunicorn starts, the two probes for the two different questions, and fsGroup so the non-root user can write the database. The checker catches the small mistakes (a missing limit, a selector typo) before kubectl does, or worse, before the cluster silently accepts them.

## Checklist

- Namespace, ConfigMap, PVC, Deployment and Service in k8s/
- Recreate with one replica; migrations in an init container
- Probes, Secret as files, ConfigMap as variables, resources, non-root
- The checker passes; the rollout finishes on kind
