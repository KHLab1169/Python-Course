import tomllib

# tomllib (standard library since 3.11) reads TOML into plain dicts and lists
POLICY = """
baseline = "baseline.json"

[[watch]]
path = "/etc/nginx"
priority = "high"
checks = ["sha256", "mode"]

[[watch]]
path = "/srv/www"
ignore = ["cache/*"]
"""

data = tomllib.loads(POLICY)
print(data["baseline"])
for entry in data["watch"]:  # [[watch]] becomes a list of tables
    print(entry["path"], entry.get("priority", "normal"), entry.get("checks", "default checks"))