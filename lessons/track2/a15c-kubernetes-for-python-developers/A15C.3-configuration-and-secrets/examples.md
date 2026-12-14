# Examples for A15C.3

## Worked example: base64 is not encryption, and reading mounted files

The first part decodes the value of a Secret as it would appear in YAML: one call gives the password back, which is why Secret YAML with real values must never be committed. The second part makes a folder like the one Kubernetes mounts for a Secret (one file per key, each ending with a newline) and reads a setting from the environment or, if it isn't set there, from the file named in `NAME_FILE`.

## Example 1: A ConfigMap and a Secret in a Deployment

The settings in a ConfigMap become environment variables; the Secret, created with `kubectl create secret` and never written in YAML, is mounted read-only as files, and the app is told where with `SECRET_KEY_FILE`. Only the ConfigMap and the Deployment go in git.
