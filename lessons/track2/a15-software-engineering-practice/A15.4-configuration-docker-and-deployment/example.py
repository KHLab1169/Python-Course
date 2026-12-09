from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    database_url: str
    port: int
    debug: bool

def from_env(env):
    missing = [k for k in ("DATABASE_URL",) if not env.get(k)]
    if missing:
        raise SystemExit("missing settings: " + ", ".join(missing))
    return Settings(env["DATABASE_URL"], int(env.get("PORT", "8000")), env.get("DEBUG", "").lower() in {"1", "true"})

print(from_env({"DATABASE_URL": "postgres://db/app", "PORT": "9090", "DEBUG": "true"}))
print(from_env({"DATABASE_URL": "sqlite:///dev.db"}))
try:
    from_env({"PORT": "9090"})
except SystemExit as stop:
    print("refused to start:", stop)
