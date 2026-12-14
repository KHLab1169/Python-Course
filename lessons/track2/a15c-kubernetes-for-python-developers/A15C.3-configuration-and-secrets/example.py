# Run: python example.py
import base64
import os
import pathlib
import tempfile

# 1. A Secret in YAML only base64-encodes its values:
#      data:
#        DATABASE_PASSWORD: VHIwdWI0ZG9yMw==
print("Decoded:", base64.b64decode("VHIwdWI0ZG9yMw==").decode())


# 2. Reading a setting from the environment or from a mounted file
def setting(name, env=os.environ):
    if name in env:
        return env[name]
    path = env.get(name + "_FILE")
    if path:
        return pathlib.Path(path).read_text().rstrip("\n")
    raise KeyError(f"set {name} or {name}_FILE")


with tempfile.TemporaryDirectory() as mount:  # what Kubernetes mounts at /run/secrets/shelf
    pathlib.Path(mount, "SECRET_KEY").write_text("from-the-mounted-file\n")
    env = {"LOG_LEVEL": "info", "SECRET_KEY_FILE": os.path.join(mount, "SECRET_KEY")}
    print("LOG_LEVEL:", setting("LOG_LEVEL", env))
    print("SECRET_KEY:", repr(setting("SECRET_KEY", env)))
    print("Raw file:", repr(pathlib.Path(mount, "SECRET_KEY").read_text()))
    try:
        setting("DATABASE_URL", env)
    except KeyError as error:
        print("Missing:", error)
