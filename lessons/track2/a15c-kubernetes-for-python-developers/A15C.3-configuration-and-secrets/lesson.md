# Configuration and secrets

Give a Python app its settings on Kubernetes: ConfigMaps for ordinary settings, Secrets for passwords and keys, as environment variables or as files, and why a Secret's base64 is not encryption.

## Idea

A15B.3 said settings and secrets come from the environment. On Kubernetes, that environment is described in YAML, which means it can end up in git; so ordinary settings and secrets are kept apart.

**ConfigMaps** hold ordinary settings: log level, feature switches, the address of another service. A Deployment can turn every key of a ConfigMap into an environment variable (`envFrom: - configMapRef`) or mount it as a folder with one file per key. ConfigMaps go in git with the rest of the YAML.

**Secrets** hold passwords, keys and tokens. They look almost the same, but Kubernetes treats them more carefully: they can be limited by access rules, kept out of `kubectl describe` output, and encrypted at rest if the cluster is set up for it. Their values in YAML are **base64-encoded, not encrypted**: anyone who can read the YAML can decode them in one command. So Secret YAML with real values never goes in git. Create Secrets from the command line (`kubectl create secret generic shelf --from-literal=SECRET_KEY=...`), from a file kept out of git, or with a tool that stores them encrypted (Sealed Secrets, SOPS) or fetches them from a secret manager (External Secrets with a cloud vault).

**Environment variables or files?** Environment variables are simplest, and fit A15B.3's settings loader. But they're fixed when the container starts, they're visible to anything that can list the process's environment, and they're often printed in crash reports. **Mounted files** (each key becomes a file, such as `/run/secrets/shelf/SECRET_KEY`) are only readable by the container, are updated in place when the Secret changes, and don't leak into logs. A common convention supports both: read `SECRET_KEY` if it's set, otherwise read the file named in `SECRET_KEY_FILE`. Files usually end with a newline, which must be stripped.

**Changing configuration.** Pods read environment variables only when they start, so after changing a ConfigMap or Secret used that way, restart the Pods: `kubectl rollout restart deployment/shelf` replaces them gradually, like any rollout.

## How

- `kubectl create configmap shelf-config --from-literal=LOG_LEVEL=info`, or a ConfigMap in YAML.
- `kubectl create secret generic shelf --from-literal=SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")`.
- In the container: `envFrom: [{configMapRef: {name: shelf-config}}]`; `env: - name: SECRET_KEY, valueFrom: {secretKeyRef: {name: shelf, key: SECRET_KEY}}`.
- As files: a `volumes:` entry with `secret: {secretName: shelf}` and a `volumeMounts:` entry with `mountPath: /run/secrets/shelf` and `readOnly: true`.
- In Python: the variable if set, else the `_FILE` path's contents with the newline stripped.
- `kubectl rollout restart deployment/shelf` after changing environment-variable settings.

## Common mistakes

**Committing Secret YAML because "it's encrypted".** base64 is an encoding; `base64 -d` reverses it.

**Printing the environment at start-up to debug configuration.** Every secret in it goes to the logs. Print names, never values.

**Forgetting the trailing newline in mounted files.** A password read with `.read()` ends with `\n`, and authentication fails for no visible reason. Strip it.

**Changing a ConfigMap and expecting running Pods to notice.** Environment variables are read once. Restart the Deployment, or read settings from mounted files.

## Key points

- ConfigMaps for settings (in git); Secrets for credentials (never in git with real values).
- A Secret's base64 is encoding, not encryption.
- Environment variables are simple; mounted files are safer and update in place.
- Support `NAME` and `NAME_FILE`; strip the newline; restart after changing environment settings.
